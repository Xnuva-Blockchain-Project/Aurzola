#!/usr/bin/env python3
"""BR02C: private, one-block Aurzola Scrypt recovery adapter.
Not a general pool. No RPC listener, credentials, consensus changes or payouts.
Limited to the verified 14218 parent and its Scrypt successor; empty template only.
"""
import argparse
import hashlib
import ipaddress
import json
import secrets
import socket
import struct
import subprocess
import sys
import time
from pathlib import Path

HEIGHT = 14219
PARENT = 'ad8f55f54713dc1540eba5a11fc7bec838550edc94b8ca8ea86be7941340cc45'
BITS = '1c068e1c'
SHARE_DIFF = 8192  # Scrypt Stratum convention: diff-1 = Bitcoin diff-1 * 2**16.
EX1_SIZE = EX2_SIZE = 4
DATA = '/mnt/raid10/europazeus/nodes/aurzola'


def log(message):
    print(time.strftime('%Y-%m-%d %H:%M:%S UTC', time.gmtime()), message, flush=True)


def h256(data):
    return hashlib.sha256(hashlib.sha256(data).digest()).digest()


def u32(n):
    return struct.pack('<I', n)


def compact(n):
    if n < 253:
        return bytes([n])
    if n <= 65535:
        return b'\xfd' + struct.pack('<H', n)
    return b'\xfe' + u32(n)


def txout(amount, script):
    return struct.pack('<Q', amount) + compact(len(script)) + script


def target(bits):
    n = int(bits, 16)
    assert 3 <= n >> 24 <= 32 and not (n & 0x00800000)
    return (n & 0x007fffff) << (8 * ((n >> 24) - 3))


def rpc_factory():
    pid = int(subprocess.check_output(['systemctl', 'show', 'aurzola.service', '-p', 'MainPID', '--value'], text=True))
    if pid <= 0:
        raise RuntimeError('Aurzola service is not running')
    exe = Path(f'/proc/{pid}/exe').resolve(strict=True)
    cli = exe.parent / 'aurzola-cli'
    args = [str(cli), '-datadir=' + DATA, '-conf=' + DATA + '/aurzola.conf']
    # Preserve the deployed private RPC endpoint if the service overrides defaults.
    for arg in Path(f'/proc/{pid}/cmdline').read_bytes().decode().split('\0'):
        if arg.startswith(('-rpcport=', '-rpccookiefile=', '-chain=')):
            args.append(arg)

    def rpc(method, *params):
        result = subprocess.run(args + [method, *map(str, params)], text=True, capture_output=True, timeout=20)
        if result.returncode:
            raise RuntimeError(f'{method}: {result.stderr.strip()}')
        out = result.stdout.strip()
        if not out:
            return None
        try:
            return json.loads(out)
        except json.JSONDecodeError:
            return out
    return rpc


class Job:
    def __init__(self, t, reward_script, ex1):
        if t['height'] != HEIGHT or t['previousblockhash'] != PARENT or t['bits'] != BITS:
            raise RuntimeError('Not the authorised Scrypt recovery parent/height/target')
        if t['transactions'] or t.get('coinbaseaux') or t.get('vbrequired'):
            raise RuntimeError('This one-block adapter requires an empty, unmodified template')
        if t.get('coinbasetxn') or t.get('recovery_outputs') or any('required' in k.lower() and 'output' in k.lower() for k in t):
            raise RuntimeError('Unexpected required coinbase output; refusing template')
        if t.get('signet_challenge') or t['coinbasevalue'] != 1000000000:
            raise RuntimeError('Unexpected network or subsidy; refusing template')
        self.target = target(t['bits'])
        if self.target != int(t['target'], 16):
            raise RuntimeError('Compact target mismatch')
        self.version = int(t['version'])
        self.ntime = int(t['curtime'])
        self.mintime = int(t['mintime'])
        self.ex1 = ex1
        self.id = secrets.token_hex(8)
        self.made = time.monotonic()
        # BIP34 height, then a single pushed extranonce1+extranonce2 value.
        height = HEIGHT.to_bytes(2, 'little')
        script_prefix = bytes([len(height)]) + height + bytes([EX1_SIZE + EX2_SIZE])
        commit = bytes.fromhex(t['default_witness_commitment'])
        if commit != bytes.fromhex('6a24aa21a9ed') + h256(bytes(64)):
            raise RuntimeError('Unexpected coinbase-only witness commitment')
        self.cb1 = u32(2) + b'\x01' + bytes(32) + b'\xff'*4 + compact(len(script_prefix)+EX1_SIZE+EX2_SIZE) + script_prefix
        self.cb2 = bytes.fromhex('feffffff') + b'\x02' + txout(t['coinbasevalue'], reward_script) + txout(0, commit) + u32(HEIGHT-1)
        # Stratum prevhash is the serialized header field with each 32-bit word swapped.
        prev = bytes.fromhex(PARENT)[::-1]
        self.stratum_prev = b''.join(prev[i:i+4][::-1] for i in range(0, 32, 4)).hex()

    def notify(self):
        return {'id': None, 'method': 'mining.notify', 'params': [self.id, self.stratum_prev, self.cb1.hex(), self.cb2.hex(), [], f'{self.version:08x}', BITS, f'{self.ntime:08x}', True]}

    def block(self, ex2, ntime, nonce):
        if len(ex2) != EX2_SIZE:
            raise ValueError('Bad extranonce2')
        cb = self.cb1 + self.ex1 + ex2 + self.cb2
        merkle = h256(cb)
        header = u32(self.version) + bytes.fromhex(PARENT)[::-1] + merkle + u32(ntime) + u32(int(BITS, 16)) + u32(nonce)
        # Stratum hashes the stripped coinbase; the submitted block includes its witness.
        witness_cb = cb[:4] + b'\x00\x01' + cb[4:-4] + b'\x01\x20' + bytes(32) + cb[-4:]
        return header, header + b'\x01' + witness_cb


def get_job(rpc, script, ex1, proposal=True):
    t = rpc('getblocktemplate', '{"rules":["segwit"]}')
    job = Job(t, script, ex1)
    if proposal:
        _, block = job.block(bytes(EX2_SIZE), job.ntime, 0)
        result = rpc('getblocktemplate', json.dumps({'mode': 'proposal', 'data': block.hex()}))
        if result is not None:
            raise RuntimeError(f'Coinbase/block proposal rejected: {result}')
    return job


def send(conn, obj):
    conn.sendall((json.dumps(obj, separators=(',', ':')) + '\n').encode())


def reply(conn, ident, result=None, error=None):
    send(conn, {'id': ident, 'result': result, 'error': error})


def hexbytes(value, size):
    if not isinstance(value, str) or len(value) != size * 2:
        raise ValueError('Invalid hex length')
    return bytes.fromhex(value)


def serve(args, rpc, script):
    secret = secrets.token_hex(12)
    share_target = (target('1d00ffff') << 16) // SHARE_DIFF
    accepted = False
    stopped_cpu = False
    deadline = None
    idle_deadline = time.monotonic() + 300
    shares = rejected = 0
    # Validate actual GBT, coinbase and witness before opening a socket.
    get_job(rpc, script, secrets.token_bytes(EX1_SIZE))
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as listener:
        listener.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        listener.bind((args.bind, args.port))
        listener.listen(2)
        listener.settimeout(1)
        log(f'PRIVATE STRATUM: stratum+tcp://{args.bind}:{args.port}; worker phoenix; password {secret}')
        log(f'Only {args.asic_ip} may connect. Waiting up to 5 minutes for authorised ASIC.')
        try:
            while not accepted and time.monotonic() < (deadline or idle_deadline):
                try:
                    conn, peer = listener.accept()
                except socket.timeout:
                    continue
                with conn:
                    if peer[0] != args.asic_ip:
                        continue
                    conn.settimeout(1)
                    subscribed = authorised = False
                    ex1 = secrets.token_bytes(EX1_SIZE)
                    job = None
                    seen = set()
                    buf = b''
                    last_poll = 0.0
                    auth_deadline = time.monotonic() + 30
                    try:
                        while not accepted and time.monotonic() < (deadline or idle_deadline):
                            now = time.monotonic()
                            if not authorised and now >= auth_deadline:
                                break
                            if authorised and now-last_poll >= 10:
                                if rpc('getblockcount') != HEIGHT-1 or rpc('getbestblockhash') != PARENT:
                                    log('Canonical parent changed; ending recovery flight')
                                    return
                                # Recheck readiness; no jobs survive loss of current leases.
                                get_job(rpc, script, ex1, proposal=False)
                                if job is None or now-job.made >= 30:
                                    job = get_job(rpc, script, ex1)
                                    seen.clear()
                                    send(conn, job.notify())
                                last_poll = time.monotonic()
                            try:
                                data = conn.recv(8192)
                            except socket.timeout:
                                continue
                            if not data:
                                break
                            buf += data
                            if len(buf) > 32768:
                                break
                            while b'\n' in buf and not accepted:
                                line, buf = buf.split(b'\n', 1)
                                if len(line) > 8192:
                                    raise ValueError('Oversized message')
                                msg = json.loads(line)
                                ident, method, p = msg.get('id'), msg.get('method'), msg.get('params', [])
                                if method == 'mining.subscribe':
                                    subscribed = True
                                    reply(conn, ident, [[['mining.set_difficulty', secrets.token_hex(8)], ['mining.notify', secrets.token_hex(8)]], ex1.hex(), EX2_SIZE])
                                elif method == 'mining.authorize':
                                    if not subscribed or not isinstance(p, list) or len(p) != 2 or p[0] != 'phoenix' or not isinstance(p[1], str) or not secrets.compare_digest(p[1], secret):
                                        reply(conn, ident, False)
                                        raise ValueError('Authentication refused')
                                    if not authorised:
                                        job = get_job(rpc, script, ex1)
                                        if deadline is None:
                                            status = rpc('getproductionminingstatus')
                                            if not status.get('finished', True):
                                                rpc('stopproductionmining')
                                                stopped_cpu = True
                                            deadline = time.monotonic() + args.seconds
                                            log('ASIC authenticated; native Aurzola session stopped for controlled flight')
                                        authorised = True
                                        last_poll = time.monotonic()
                                    reply(conn, ident, True)
                                    send(conn, {'id': None, 'method': 'mining.set_difficulty', 'params': [SHARE_DIFF]})
                                    send(conn, job.notify())
                                elif method == 'mining.extranonce.subscribe':
                                    reply(conn, ident, True)
                                elif method == 'mining.configure':
                                    reply(conn, ident, {x: False for x in (p[0] if p and isinstance(p[0], list) else []) if isinstance(x, str)})
                                elif method == 'mining.suggest_difficulty':
                                    reply(conn, ident, True)
                                elif method == 'mining.submit':
                                    try:
                                        if not authorised or not isinstance(p, list) or len(p) != 5 or p[0] != 'phoenix' or job is None or p[1] != job.id or time.monotonic()-job.made > 45:
                                            raise ValueError('Unauthorised or stale job')
                                        x2 = hexbytes(p[2], EX2_SIZE)
                                        ts = int.from_bytes(hexbytes(p[3], 4), 'big')
                                        nonce = int.from_bytes(hexbytes(p[4], 4), 'big')
                                        if not max(job.mintime, job.ntime) <= ts <= int(time.time())+30:
                                            raise ValueError('Invalid ntime')
                                        key = (x2, ts, nonce)
                                        if key in seen or len(seen) >= 50000:
                                            raise ValueError('Duplicate or excessive share')
                                        seen.add(key)
                                        header, block = job.block(x2, ts, nonce)
                                        proof = int.from_bytes(hashlib.scrypt(header, salt=header, n=1024, r=1, p=1, dklen=32), 'little')
                                        if proof <= job.target:
                                            # Check the current template again; node also rechecks on final submission.
                                            get_job(rpc, script, ex1, proposal=False)
                                            blockid = h256(header)[::-1].hex()
                                            result = rpc('submitblock', block.hex())
                                            if result is not None:
                                                raise ValueError(f'Block rejected: {result}')
                                            if rpc('getblockhash', HEIGHT) != blockid:
                                                raise ValueError('Submission returned success, but active chain did not match')
                                            accepted = True
                                            log(f'ACCEPTED MAINNET BLOCK {HEIGHT} {blockid}')
                                            reply(conn, ident, True)
                                        elif proof <= share_target:
                                            shares += 1
                                            if shares == 1 or shares % 10 == 0:
                                                log(f'Valid Scrypt shares {shares}; rejected {rejected}')
                                            reply(conn, ident, True)
                                        else:
                                            raise ValueError('Low difficulty share')
                                    except ValueError as exc:
                                        rejected += 1
                                        if rejected <= 5 or rejected % 20 == 0:
                                            log(f'Rejected share: {exc}')
                                        reply(conn, ident, False, [23, str(exc), None])
                                else:
                                    reply(conn, ident, None, [20, 'Unsupported method', None])
                    except (ConnectionError, OSError, ValueError) as exc:
                        log(f'Stratum connection closed: {exc}')
        finally:
            if stopped_cpu:
                try:
                    rpc('startproductionmining', args.reward_address, args.cpu_threads)
                    log('Native CPU session resumed')
                except Exception as exc:
                    log(f'Native CPU restart requires operator attention: {exc}')
            log(f'Flight ended; accepted block={accepted}; shares={shares}; rejected={rejected}. Switch ASIC off.')


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--bind', default='192.168.1.109')
    p.add_argument('--port', type=int, default=3333)
    p.add_argument('--asic-ip', required=True)
    p.add_argument('--reward-address', required=True, help='Existing verified central Aurzola treasury address')
    p.add_argument('--seconds', type=int, default=600)
    p.add_argument('--cpu-threads', type=int, default=2)
    a = p.parse_args()
    lan = ipaddress.IPv4Network('192.168.1.0/24')
    if ipaddress.IPv4Address(a.bind) not in lan or ipaddress.IPv4Address(a.asic_ip) not in lan or a.bind == a.asic_ip:
        p.error('Bind and ASIC must be distinct addresses on the private T620 LAN')
    if not 1 <= a.seconds <= 600 or not 1 <= a.cpu_threads <= 16 or not 1024 <= a.port <= 65535:
        p.error('Invalid duration, thread count or nonprivileged port')
    rpc = rpc_factory()
    bci = rpc('getblockchaininfo')
    if bci['chain'] != 'main' or bci['blocks'] != HEIGHT-1 or bci['bestblockhash'] != PARENT:
        raise RuntimeError('Canonical Aurzola recovery parent no longer active')
    address = rpc('validateaddress', a.reward_address)
    if not address.get('isvalid') or not address.get('scriptPubKey'):
        raise RuntimeError('Treasury address invalid')
    script = bytes.fromhex(address['scriptPubKey'])
    serve(a, rpc, script)


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        log('Operator ended recovery flight')
    except Exception as exc:
        log(f'STOP: {exc}')
        sys.exit(1)
