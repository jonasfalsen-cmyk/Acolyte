"""Structural checks for the standalone New Recruit XML scaffold.

Run from repository root:
    python -m unittest discover -s tests -v

These checks validate XML structure and internal IDs/references only. They do
not replace importing the files into New Recruit Builder.
"""
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
GST = ROOT / "Acolyte.gst"
CAT = ROOT / "Acolyte Retinue.cat"
NS = {
    "gst": "http://www.battlescribe.net/schema/gameSystemSchema",
    "cat": "http://www.battlescribe.net/schema/catalogueSchema",
}


def ids_in(root):
    return [element.attrib["id"] for element in root.iter() if "id" in element.attrib]


class CatalogueStructureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.gst = ET.parse(GST).getroot()
        cls.cat = ET.parse(CAT).getroot()

    def test_both_xml_files_are_well_formed(self):
        self.assertEqual(self.gst.tag, f'{{{NS["gst"]}}}gameSystem')
        self.assertEqual(self.cat.tag, f'{{{NS["cat"]}}}catalogue')

    def test_ids_are_unique_within_each_file(self):
        for root in (self.gst, self.cat):
            ids = ids_in(root)
            self.assertEqual(len(ids), len(set(ids)))

    def test_catalogue_references_its_game_system(self):
        self.assertEqual(self.cat.attrib["gameSystemId"], self.gst.attrib["id"])

    def test_catalogue_profile_types_exist_in_game_system(self):
        profile_type_ids = {
            element.attrib["id"]
            for element in self.gst.findall(".//gst:profileType", NS)
        }
        used_type_ids = {
            element.attrib["typeId"]
            for element in self.cat.findall(".//cat:profile", NS)
            if "typeId" in element.attrib
        }
        self.assertTrue(used_type_ids.issubset(profile_type_ids))

    def test_game_system_profile_types_use_characteristic_types_schema(self):
        profile_types = self.gst.findall("./gst:profileTypes/gst:profileType", NS)
        self.assertGreater(len(profile_types), 0)
        for profile_type in profile_types:
            self.assertIsNotNone(
                profile_type.find("./gst:characteristicTypes", NS),
                profile_type.attrib.get("name"),
            )
            self.assertIsNone(profile_type.find("./gst:characteristics", NS))

    def test_operative_profile_has_resource_and_keyword_fields(self):
        operative = next(
            item for item in self.gst.findall(".//gst:profileType", NS)
            if item.attrib.get("name") == "Operative Profile"
        )
        names = {
            item.attrib["name"]
            for item in operative.findall("./gst:characteristicTypes/gst:characteristicType", NS)
        }
        self.assertTrue({
            "Wargear Capacity", "Follower Capacity Cost", "Keywords", "Level", "XP"
        }.issubset(names))

    def test_ordo_path_and_background_groups_are_single_choice(self):
        groups = self.cat.findall(".//cat:selectionEntryGroup", NS)
        by_name = {group.attrib["name"]: group for group in groups}
        for name in (
            "Ordo (choose one)", "Path (choose one)", "Background (choose one)"
        ):
            self.assertIn(name, by_name)
            constraints = by_name[name].findall("./cat:constraints/cat:constraint", NS)
            limits = {
                item.attrib["type"]: item.attrib["value"]
                for item in constraints
            }
            self.assertEqual(limits.get("min"), "1")
            self.assertEqual(limits.get("max"), "1")


    def test_provisional_follower_pool_has_eight_draft_entries(self):
        groups = self.cat.findall(".//cat:selectionEntryGroup", NS)
        pool = next(group for group in groups if group.attrib.get("name") == "Draft Followers — provisional reference data")
        entries = pool.findall("./cat:selectionEntries/cat:selectionEntry", NS)
        self.assertEqual(len(entries), 8)
        for entry in entries:
            profile = entry.find(".//cat:profile", NS)
            names = {item.attrib["name"] for item in profile.findall(".//cat:characteristic", NS)}
            self.assertTrue({"Level", "XP"}.issubset(names))
        for entry in entries:
            self.assertTrue(any(rule.attrib.get("name") == "Provisional reference data — not authoritative" for rule in entry.findall(".//cat:rule", NS)))

    def test_provisional_equipment_groups_are_present_and_counted(self):
        groups = {group.attrib.get("name"): group for group in self.cat.findall(".//cat:selectionEntryGroup", NS)}
        expected = {
            "Draft Wargear — reference WP only": 38,
            "Draft Basic Equipment — reference EP only": 31,
            "Draft Rare Equipment — reference EP only": 11,
        }
        for name, count in expected.items():
            self.assertIn(name, groups)
            entries = groups[name].findall("./cat:selectionEntries/cat:selectionEntry", NS)
            self.assertEqual(len(entries), count)

    def test_reference_cost_types_are_separate_from_authoritative_ep(self):
        names = {item.attrib["name"] for item in self.gst.findall(".//gst:costType", NS)}
        self.assertTrue({"EP", "Reference EP (provisional)", "Reference WP (provisional)"}.issubset(names))


    def test_leader_links_all_creator_choice_groups(self):
        leader = next(
            item for item in self.cat.findall(".//cat:selectionEntry", NS)
            if item.attrib.get("name") == "Acolyte Leader"
        )
        links = leader.findall("./cat:entryLinks/cat:entryLink", NS)
        targets = {item.attrib["targetId"] for item in links}
        expected = {
            "a6c0a1e0-0001-4a01-8000-000000000401",
            "a6c0a1e0-0001-4a01-8000-000000000402",
            "a6c0a1e0-0001-4a01-8000-000000000403",
            "a6c0a1e0-0001-4a01-8000-000000000690",
            "a6c0a1e0-0001-4a01-8000-0000000001299",
            "a6c0a1e0-0001-4a01-8000-0000000001399",
            "a6c0a1e0-0001-4a01-8000-0000000001499",
        }
        self.assertTrue(expected.issubset(targets))

    def test_common_follower_rule_is_present(self):
        rules = self.cat.findall(".//cat:rule", NS)
        self.assertTrue(any(rule.attrib.get("name") == "Common Followers" for rule in rules))


if __name__ == "__main__":
    unittest.main()
