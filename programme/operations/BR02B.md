# Beta Rocket 02B — Pure proof-of-work reference

This source candidate ports the successful Uminta BR02A native producer lifecycle to Aurzola's pure-PoW historical chain. It explicitly replaces the live, incident-specific 14218/seven-day recovery admission with renewable exact-parent recovery corroboration. The older incident fixture remains for historical tests; it is no longer called by live producers.

## Common producer policy

- `startproductionmining address threads`, `stopproductionmining`, `getproductionminingstatus` use the same native engine/session interface as Uminta. Start may wait without granting mining permission; stop synchronously joins the worker. Mainnet synchronous generation helpers direct the operator to that session instead of creating a second producer.
- The optional P2P recovery request/response uses a one-use nonce, exact genesis, height and parent, 30-second response deadline/cadence and 120-second positive lease. Two distinct automatic outbound network groups must corroborate the same locally validated parent. That is a topology diversity check, not evidence of separate ownership or remote validation. Manual and inbound connections never vote. Disconnect and parent changes revoke evidence.
- Ordinary IBD remains untouched. Historical anchor, minimum work, chainstate, best header, scripts, local UTXO tip and outstanding competing work are checked before recovery; current peer leases are rechecked by assembly and local admission.
- Mainnet GBT, IPC templates and local `submitblock` use the common readiness decision. Mainnet `submitblock` is now the guarded private local producer endpoint; ordinary incoming P2P blocks still use normal validation.
- Remote wallet-disabled validators must receive the compatible optional P2P protocol before the stale producer can obtain quorum. They need not enable mining.

## Aurzola-specific invariants

No change to consensus, genesis, block 1, buried anchor, proof-of-work target, retarget arithmetic, monetary recovery, Quantum Shield height, RandomX height, wallet custody or monetary policy. Phoenix can be used through a compatible private ASIC bridge using GBT and submission only when readiness authorises it. Do not expose RPC or change difficulty to regain liveness.

This is a controlled live-flight source candidate, not a public Beta release. Build and peer deployment are outstanding at commit time; accepted blocks, independent peer propagation, treasury credit and sustained operation remain live evidence requirements.
