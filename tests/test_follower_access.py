"""Executable checks for the Stage 5 follower access contract.

Run from the repository root:
    python -m unittest discover -s tests -v

Uses only the Python standard library.
"""
from __future__ import annotations

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEST_DATA = ROOT / "stage-5" / "roster_builder_access_tests.json"


def evaluate(case: dict, fixtures: dict) -> str:
    data = case["input"]

    if data.get("auxiliary_selected"):
        return "exclude_from_persistent_follower_capacity"

    scope = data.get("access_scope")
    if scope is None:
        return "block_rules_validation"

    if scope == "common":
        access = "allow_access"
    elif scope == "ordo_specific":
        fixture = next(
            (item for item in fixtures.values() if item.get("id") == data.get("follower")),
            {},
        )
        allowed = fixture.get("allowed", [])
        access = (
            "allow_access"
            if {"ordo": data.get("ordo"), "path": data.get("path")} in allowed
            else "reject_access"
        )
    else:
        return "block_rules_validation"

    if access != "allow_access":
        return access

    if "base_capacity_cost" in data:
        keywords = {str(value).casefold() for value in (data.get("keywords") or [])}
        surcharge = 1 if data.get("pariah") and "machine" not in keywords else 0
        effective_cost = data["base_capacity_cost"] + surcharge
        if effective_cost > data.get("capacity_available", 0):
            return "reject_capacity"

    if "operative_wargear_capacity" in data:
        wargear_ok = data["operative_wargear_used"] <= data["operative_wargear_capacity"]
        ep_ok = data["retinue_ep_used"] <= data["retinue_ep_allowance"]
        if wargear_ok and not ep_ok:
            return "wargear_pass_ep_fail"
        if not wargear_ok and ep_ok:
            return "wargear_fail_ep_pass"
        if not wargear_ok and not ep_ok:
            return "wargear_fail_ep_fail"

    return access


class FollowerAccessContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        with TEST_DATA.open(encoding="utf-8") as handle:
            cls.spec = json.load(handle)

    def test_all_acceptance_cases(self) -> None:
        fixtures = self.spec["fixtures"]
        for case in self.spec["tests"]:
            with self.subTest(case=case["id"]):
                self.assertEqual(evaluate(case, fixtures), case["expected"])

    def test_common_follower_is_available_in_all_six_combinations(self) -> None:
        cases = [
            case for case in self.spec["tests"]
            if case["id"].startswith("common_follower_available_")
        ]
        self.assertEqual(len(cases), 6)
        self.assertTrue(all(case["expected"] == "allow_access" for case in cases))

    def test_unknown_scope_never_defaults_to_common(self) -> None:
        case = next(
            case for case in self.spec["tests"]
            if case["id"] == "unknown_scope_blocks_rules_validation"
        )
        self.assertEqual(evaluate(case, self.spec["fixtures"]), "block_rules_validation")


if __name__ == "__main__":
    unittest.main()
