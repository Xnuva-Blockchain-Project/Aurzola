#!/usr/bin/env python3
"""Read-only schema-v1 Quantum Shield status adapter for external consumers.

No RPC transport, signing, activation, balance or custody operations. This
adapter deliberately cannot assert production protection: the current v1
candidate contract has no qualified production-active interpretation.
"""
import json
import re
import sys
import unittest

BOOL_FIELDS = (
    "candidate_native_paths_built", "candidate_wallet_built",
    "fixture_enforcement_enabled", "legacy_outputs_protected",
    "candidate_modules_built", "provider_available", "consensus_integrated",
    "protected_receiving_enabled", "protected_spending_enabled",
)
CHAINS = {"main", "test", "testnet4", "signet", "regtest"}

def interpret_status(raw):
    unavailable = {"state": "unknown", "production_protection_verified": False}
    if not isinstance(raw, dict):
        return unavailable
    if type(raw.get("schema_version")) is not int or raw["schema_version"] != 1:
        return unavailable
    if any(type(raw.get(k)) is not bool for k in BOOL_FIELDS):
        return unavailable
    chain, height, tip = raw.get("chain"), raw.get("blocks"), raw.get("bestblockhash")
    if not isinstance(chain, str) or chain not in CHAINS:
        return unavailable
    if type(height) is not int or height < -1 or height > 2147483647:
        return unavailable
    if not isinstance(tip, str) or not re.fullmatch(r"[0-9a-f]{64}", tip):
        return unavailable
    if (height == -1) != (tip == "0" * 64):
        return unavailable
    if raw.get("status") != "not_integrated" or raw.get("activation_status") != "not_configured":
        return unavailable
    if any(raw[k] for k in ("legacy_outputs_protected", "consensus_integrated",
                             "protected_receiving_enabled", "protected_spending_enabled")):
        return unavailable
    if raw["fixture_enforcement_enabled"] and (
        chain != "regtest" or not raw["candidate_native_paths_built"]
        or not raw["candidate_modules_built"]
    ):
        return unavailable
    if raw["candidate_wallet_built"] and not raw["candidate_native_paths_built"]:
        return unavailable
    if raw["provider_available"] and not raw["candidate_modules_built"]:
        return unavailable
    return {
        "state": "regtest_fixture_only" if raw["fixture_enforcement_enabled"] else "production_inactive",
        "production_protection_verified": False,
        "chain": chain, "blocks": height, "bestblockhash": tip,
        "candidate_native_paths_built": raw["candidate_native_paths_built"],
        "candidate_wallet_built": raw["candidate_wallet_built"],
        "provider_available": raw["provider_available"],
    }

def project_operator_status(raw, *, role, expected_chain, expected_height,
                            expected_tip, source_verified):
    """Project a fresh, independently matched observation; never authorise funds.

    Caller must authenticate the configured chain/node (including genesis)
    independently and acquire the expected tip from its current observation.
    A cached result must not be used as a new observation.
    """
    unavailable = {"state": "unknown", "production_protection_verified": False,
                   "display_only": True}
    if role not in ("explorer", "treasury") or source_verified is not True:
        return unavailable
    if type(expected_height) is not int or expected_height < 0:
        return unavailable
    status = interpret_status(raw)
    if (status["state"] == "unknown" or status.get("chain") != expected_chain
            or status.get("blocks") != expected_height
            or status.get("bestblockhash") != expected_tip):
        return unavailable
    # The public and treasury views both exclude provider internals, wallet
    # information and arbitrary RPC notice text. A fixture is never a live
    # production status, even if supplied by an otherwise trusted test node.
    if status["state"] != "production_inactive" or expected_chain != "main":
        return unavailable
    return {"state": "production_inactive", "production_protection_verified": False,
            "display_only": True, "chain": expected_chain, "blocks": expected_height,
            "bestblockhash": expected_tip}


class StatusContract(unittest.TestCase):
    def setUp(self):
        self.raw = dict.fromkeys(BOOL_FIELDS, False)
        self.raw.update(schema_version=1, chain="main", blocks=14218,
                        bestblockhash="1" * 64, status="not_integrated",
                        activation_status="not_configured",
                        candidate_native_paths_built=True,
                        candidate_wallet_built=True, candidate_modules_built=True,
                        provider_available=True)

    def test_inactive_even_with_provider(self):
        result = interpret_status(self.raw)
        self.assertEqual(result["state"], "production_inactive")
        self.assertFalse(result["production_protection_verified"])
        self.assertEqual(result["blocks"], 14218)

    def test_fixture_only(self):
        self.raw.update(chain="regtest", fixture_enforcement_enabled=True)
        self.assertEqual(interpret_status(self.raw)["state"], "regtest_fixture_only")
        self.assertFalse(interpret_status(self.raw)["production_protection_verified"])
        self.raw["chain"] = "main"
        self.assertEqual(interpret_status(self.raw)["state"], "unknown")

    def test_fail_closed(self):
        mutations = [
            {"schema_version": 2}, {"schema_version": True}, {"blocks": True},
            {"blocks": -2}, {"bestblockhash": "bogus"}, {"bestblockhash": "0"*64},
            {"chain": []}, {"chain": "unknown"}, {"provider_available": "true"},
            {"consensus_integrated": True}, {"legacy_outputs_protected": True},
            {"protected_receiving_enabled": True}, {"protected_spending_enabled": True},
            {"activation_status": "active"}, {"status": "integrated"},
            {"candidate_native_paths_built": False}, {"candidate_modules_built": False},
        ]
        for change in mutations:
            with self.subTest(change=change):
                self.assertEqual(interpret_status(dict(self.raw, **change)),
                                 {"state": "unknown", "production_protection_verified": False})
        for field in (*BOOL_FIELDS, "chain", "blocks", "bestblockhash",
                      "schema_version", "status", "activation_status"):
            with self.subTest(missing=field):
                value = dict(self.raw)
                del value[field]
                self.assertEqual(interpret_status(value)["state"], "unknown")
        for value in (None, [], "error", {"error": "RPC unavailable"}):
            self.assertEqual(interpret_status(value)["state"], "unknown")

    def test_operator_projection(self):
        context = dict(expected_chain="main", expected_height=14218,
                       expected_tip="1"*64, source_verified=True)
        for role in ("explorer", "treasury"):
            with self.subTest(role=role):
                result = project_operator_status(self.raw, role=role, **context)
                self.assertEqual(result["state"], "production_inactive")
                self.assertTrue(result["display_only"])
                self.assertFalse(result["production_protection_verified"])
                self.assertNotIn("provider_available", result)
                for change in ({"expected_tip": "2"*64}, {"expected_height": 14217},
                               {"expected_chain": "regtest"}, {"source_verified": False},
                               {"source_verified": 1}, {"expected_height": True}):
                    self.assertEqual(project_operator_status(
                        self.raw, role=role, **dict(context, **change))["state"], "unknown")
                fixture = dict(self.raw, chain="regtest", fixture_enforcement_enabled=True)
                self.assertEqual(project_operator_status(
                    fixture, role=role, **dict(context, expected_chain="regtest"))["state"], "unknown")
                self.assertEqual(project_operator_status(None, role=role, **context)["state"], "unknown")
        self.assertEqual(project_operator_status(self.raw, role="payment", **context)["state"], "unknown")

    def test_tip_update_and_unknown_extra_field(self):
        first = interpret_status(self.raw)
        self.raw.update(blocks=14217, bestblockhash="2"*64, future_metadata="ignored")
        second = interpret_status(self.raw)
        self.assertNotEqual(first["bestblockhash"], second["bestblockhash"])
        self.assertEqual(second["blocks"], 14217)
        self.assertFalse(second["production_protection_verified"])

if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test"]:
        unittest.main(argv=[sys.argv[0]], verbosity=2)
    elif not sys.argv[1:]:
        try:
            data = sys.stdin.read(65537)
            result = interpret_status(json.loads(data)) if len(data) <= 65536 else interpret_status(None)
        except (ValueError, RecursionError):
            result = interpret_status(None)
        print(json.dumps(result, sort_keys=True))
    else:
        sys.exit("usage: quantumshield_status.py [--self-test]")
