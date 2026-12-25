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
        cls.gst_ids = set(ids_in(cls.gst))
        cls.cat_ids = set(ids_in(cls.cat))

    def test_both_xml_files_are_well_formed(self):
        self.assertEqual(self.gst.tag, f'{{{NS["gst"]}}}gameSystem')
        self.assertEqual(self.cat.tag, f'{{{NS["cat"]}}}catalogue')

    def test_catalogue_metadata_matches_game_system(self):
        self.assertEqual(self.cat.attrib["gameSystemId"], self.gst.attrib["id"])
        self.assertEqual(self.cat.attrib["gameSystemRevision"], self.gst.attrib["revision"])
        self.assertEqual(self.cat.attrib["battleScribeVersion"], "2.03")
        self.assertEqual(self.cat.attrib["type"], "catalogue")
        self.assertEqual(self.cat.attrib["library"], "false")

    def test_ids_are_unique_within_each_file(self):
        for root in (self.gst, self.cat):
            ids = ids_in(root)
            self.assertEqual(len(ids), len(set(ids)))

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
        self.assertTrue(used_type_ids)
        self.assertTrue(used_type_ids.issubset(profile_type_ids))

    def test_profile_names_match_referenced_profile_types(self):
        profile_types = {
            element.attrib["id"]: element.attrib["name"]
            for element in self.gst.findall(".//gst:profileType", NS)
        }
        for profile in self.cat.findall(".//cat:profile", NS):
            self.assertEqual(profile.attrib["typeName"], profile_types[profile.attrib["typeId"]])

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

    def test_catalogue_costs_reference_defined_numeric_cost_types(self):
        defined = {
            item.attrib["id"]: item.attrib["name"]
            for item in self.cat.findall("./cat:costTypes/cat:costType", NS)
        }
        self.assertTrue(defined)
        for cost in self.cat.findall(".//cat:cost", NS):
            self.assertIn(cost.attrib["typeId"], defined)
            self.assertEqual(cost.attrib["name"], defined[cost.attrib["typeId"]])
            self.assertGreaterEqual(float(cost.attrib["value"]), 0)
        self.assertFalse(any(
            cost.attrib.get("value", "").lower() == "null"
            for cost in self.cat.findall(".//cat:cost", NS)
        ))

    def test_all_catalogue_link_targets_resolve(self):
        available = self.cat_ids | self.gst_ids
        for element in self.cat.iter():
            target = element.attrib.get("targetId")
            if target:
                self.assertIn(target, available, f"Unresolved targetId on {element.tag}: {target}")

    def test_catalogue_root_uses_schema_supported_child_order(self):
        names = [child.tag.rsplit("}", 1)[-1] for child in list(self.cat)]
        allowed_order = [
            "publications", "costTypes", "profileTypes", "categoryEntries",
            "forceEntries", "selectionEntries", "entryLinks", "rules",
            "infoLinks", "sharedSelectionEntries", "sharedSelectionEntryGroups",
            "sharedRules", "sharedProfiles", "sharedInfoGroups",
            "sharedForceEntries", "sharedAssociations", "catalogueLinks",
        ]
        positions = [allowed_order.index(name) for name in names]
        self.assertEqual(positions, sorted(positions))
        self.assertIn("sharedSelectionEntryGroups", names)
        self.assertNotIn("selectionEntryGroups", names)

    def test_root_force_entry_links_to_game_system_retinue_category(self):
        force_entries = self.cat.findall("./cat:forceEntries/cat:forceEntry", NS)
        self.assertEqual(len(force_entries), 1)
        force = force_entries[0]
        self.assertEqual(force.attrib["name"], "Acolyte Retinue")
        links = force.findall("./cat:categoryLinks/cat:categoryLink", NS)
        self.assertEqual(len(links), 1)
        self.assertEqual(links[0].attrib["targetId"], "a6c0a1e0-0001-4a01-8000-000000000051")
        self.assertEqual(links[0].attrib["primary"], "true")

    def test_leader_is_an_importable_root_selection_entry(self):
        leader = next(
            item for item in self.cat.findall("./cat:selectionEntries/cat:selectionEntry", NS)
            if item.attrib.get("name") == "Acolyte Leader"
        )
        self.assertEqual(leader.attrib.get("type"), "unit")
        self.assertEqual(leader.attrib.get("import"), "true")
        category_links = leader.findall("./cat:categoryLinks/cat:categoryLink", NS)
        self.assertTrue(any(link.attrib.get("targetId") == "a6c0a1e0-0001-4a01-8000-000000000051" for link in category_links))

    def test_ordo_is_a_required_configuration_selection(self):
        force = self.cat.find("./cat:forceEntries/cat:forceEntry", NS)
        self.assertIsNone(force.find("./cat:entryLinks", NS))
        ordo = self.cat.find("./cat:sharedSelectionEntries/cat:selectionEntry[@name='Ordo']", NS)
        self.assertIsNotNone(ordo)
        self.assertEqual(ordo.attrib["type"], "upgrade")
        config_links = ordo.findall("./cat:categoryLinks/cat:categoryLink", NS)
        self.assertEqual(len(config_links), 1)
        self.assertEqual(config_links[0].attrib["name"], "Configuration")
        self.assertEqual(config_links[0].attrib["targetId"], "a6c0a1e0-0001-4a01-8000-000000003300")
        nested = ordo.findall("./cat:entryLinks/cat:entryLink", NS)
        self.assertEqual(len(nested), 1)
        self.assertEqual(nested[0].attrib["targetId"], "a6c0a1e0-0001-4a01-8000-000000000401")
        limits = {
            item.attrib["type"]: item.attrib["value"]
            for item in ordo.findall("./cat:constraints/cat:constraint", NS)
        }
        self.assertEqual(limits, {"min": "1", "max": "1"})

    def test_ordo_configuration_category_is_defined_by_game_system(self):
        force_type = self.gst.find("./gst:forceTypes/gst:forceType", NS)
        categories = force_type.findall("./gst:categories/gst:category", NS)
        config = [item for item in categories if item.attrib.get("name") == "Configuration"]
        self.assertEqual(len(config), 1)
        self.assertEqual(config[0].attrib["id"], "a6c0a1e0-0001-4a01-8000-000000003300")

    def test_leader_is_root_entry_with_no_duplicate_root_link(self):
        leader = self.cat.find("./cat:selectionEntries/cat:selectionEntry[@name='Acolyte Leader']", NS)
        self.assertIsNotNone(leader)
        root_links = self.cat.findall("./cat:entryLinks/cat:entryLink", NS)
        self.assertFalse(any(link.attrib.get("targetId") == leader.attrib["id"] for link in root_links))
        ordo = self.cat.find("./cat:selectionEntries/cat:selectionEntry[@name='Ordo']", NS)
        self.assertIsNotNone(ordo)
        self.assertTrue(any(link.attrib.get("targetId") == ordo.attrib["id"] for link in root_links))

    def test_root_links_expose_ordo_then_eight_followers_in_order(self):
        links = self.cat.findall("./cat:entryLinks/cat:entryLink", NS)
        targets = {link.attrib["targetId"] for link in links}
        expected = {
            "a6c0a1e0-0001-4a01-8000-000000000700",
            "a6c0a1e0-0001-4a01-8000-000000000710",
            "a6c0a1e0-0001-4a01-8000-000000000720",
            "a6c0a1e0-0001-4a01-8000-000000000730",
            "a6c0a1e0-0001-4a01-8000-000000000740",
            "a6c0a1e0-0001-4a01-8000-000000000750",
            "a6c0a1e0-0001-4a01-8000-000000000760",
            "a6c0a1e0-0001-4a01-8000-000000000770",
        }
        self.assertEqual(len(links), 9)
        self.assertEqual(links[0].attrib["targetId"], "a6c0a1e0-0001-4a01-8000-000000003310")
        self.assertEqual(links[0].attrib["name"], "Ordo")
        self.assertEqual([int(link.attrib["sortIndex"]) for link in links], list(range(9)))
        self.assertTrue(expected.issubset(targets))

    def test_path_is_nested_under_each_ordo_not_the_leader(self):
        leader = self.cat.find("./cat:selectionEntries/cat:selectionEntry[@name='Acolyte Leader']", NS)
        self.assertFalse(any(link.attrib.get("targetId") == "a6c0a1e0-0001-4a01-8000-000000000402" for link in leader.findall("./cat:entryLinks/cat:entryLink", NS)))
        for name in ("Ordo Malleus", "Ordo Xenos", "Ordo Hereticus"):
            entry = self.cat.find(f".//cat:selectionEntry[@name='{name}']", NS)
            self.assertTrue(any(link.attrib.get("targetId") == "a6c0a1e0-0001-4a01-8000-000000000402" for link in entry.findall("./cat:entryLinks/cat:entryLink", NS)))

    def test_leader_background_choice_precedes_equipment_categories(self):
        leader = self.cat.find("./cat:selectionEntries/cat:selectionEntry[@name='Acolyte Leader']", NS)
        links = leader.findall("./cat:entryLinks/cat:entryLink", NS)
        self.assertEqual(links[0].attrib["name"], "01 — Background")
        self.assertEqual(links[0].attrib["targetId"], "a6c0a1e0-0001-4a01-8000-000000000403")
        self.assertEqual([link.attrib["name"] for link in links[1:]], [
            "02 — Armor", "03 — Pistols", "04 — Ranged Weapons",
            "05 — Melee Weapons", "06 — Equipment", "07 — Rare Items"
        ])
        self.assertEqual([int(link.attrib["sortIndex"]) for link in links], list(range(7)))
        self.assertTrue(all(link.attrib.get("collapsible") == "true" for link in links[1:]))

    def test_every_operative_has_six_equipment_categories(self):
        expected = {
            "a6c0a1e0-0001-4a01-8000-000000002101",
            "a6c0a1e0-0001-4a01-8000-000000002102",
            "a6c0a1e0-0001-4a01-8000-000000002103",
            "a6c0a1e0-0001-4a01-8000-000000002104",
            "a6c0a1e0-0001-4a01-8000-000000001399",
            "a6c0a1e0-0001-4a01-8000-000000001499",
        }
        for name in ("Acolyte Leader", "Canid", "Gyrinx", "Hiver", "Off-Worlder", "Ogryn", "Serviceman", "Servitor", "Servo-skull"):
            entry = self.cat.find(f".//cat:selectionEntry[@name='{name}']", NS)
            linked = {link.attrib.get("targetId") for link in entry.findall("./cat:entryLinks/cat:entryLink", NS)}
            self.assertTrue(expected.issubset(linked), name)

    def test_ordo_path_and_background_groups_are_single_choice(self):
        groups = self.cat.findall(".//cat:selectionEntryGroup", NS)
        by_name = {group.attrib["name"]: group for group in groups}
        for name in (
            "Ordo — choose once at creation", "Path — choose once at creation", "Background — choose once at creation"
        ):
            self.assertIn(name, by_name)
            constraints = by_name[name].findall("./cat:constraints/cat:constraint", NS)
            limits = {item.attrib["type"]: item.attrib["value"] for item in constraints}
            self.assertEqual(limits.get("min"), "1")
            self.assertEqual(limits.get("max"), "1")

    def test_provisional_follower_pool_has_eight_draft_entries(self):
        groups = self.cat.findall(".//cat:selectionEntryGroup", NS)
        pool = next(group for group in groups if group.attrib.get("name") == "Followers — provisional reference data")
        entries = pool.findall("./cat:selectionEntries/cat:selectionEntry", NS)
        self.assertEqual(len(entries), 8)
        for entry in entries:
            profile = entry.find(".//cat:profile", NS)
            names = {item.attrib["name"] for item in profile.findall(".//cat:characteristic", NS)}
            self.assertTrue({"Level", "XP"}.issubset(names))
            self.assertTrue(any(rule.attrib.get("name") == "Provisional reference data — not authoritative" for rule in entry.findall(".//cat:rule", NS)))

    def test_equipment_groups_are_collapsible(self):
        groups = {group.attrib.get("name"): group for group in self.cat.findall(".//cat:selectionEntryGroup", NS)}
        for name in ("Armor", "Pistols", "Ranged Weapons", "Melee Weapons", "Equipment", "Rare Items"):
            self.assertEqual(groups[name].attrib.get("collapsible"), "true", name)

    def test_every_operative_equipment_link_has_explicit_order_and_collapses(self):
        expected = {
            "Acolyte Leader": [("02 — Armor", 1), ("03 — Pistols", 2), ("04 — Ranged Weapons", 3), ("05 — Melee Weapons", 4), ("06 — Equipment", 5), ("07 — Rare Items", 6)],
            "Canid": [("01 — Armor", 0), ("02 — Pistols", 1), ("03 — Ranged Weapons", 2), ("04 — Melee Weapons", 3), ("05 — Equipment", 4), ("06 — Rare Items", 5)],
        }
        for name, ordered in expected.items():
            entry = self.cat.find(f".//cat:selectionEntry[@name='{name}']", NS)
            links = entry.findall("./cat:entryLinks/cat:entryLink", NS)
            relevant = [(link.attrib["name"], int(link.attrib["sortIndex"])) for link in links if "Armor" in link.attrib["name"] or "Pistols" in link.attrib["name"] or "Weapons" in link.attrib["name"] or "Equipment" in link.attrib["name"] or "Rare Items" in link.attrib["name"]]
            self.assertEqual(relevant, ordered, name)
            self.assertTrue(all(link.attrib.get("collapsible") == "true" for link in links if link.attrib["name"] not in ("01 — Background", "Optimised Gait")), name)

    def test_provisional_equipment_groups_are_present_and_counted(self):
        groups = {group.attrib.get("name"): group for group in self.cat.findall(".//cat:selectionEntryGroup", NS)}
        expected = {
            "Armor": 4,
            "Pistols": 6,
            "Ranged Weapons": 21,
            "Melee Weapons": 7,
            "Equipment": 30,
            "Rare Items": 11,
        }
        for name, count in expected.items():
            self.assertIn(name, groups)
            entries = groups[name].findall("./cat:selectionEntries/cat:selectionEntry", NS)
            self.assertEqual(len(entries), count)
        self.assertIsNotNone(groups["Ranged Weapons"].find("./cat:selectionEntries/cat:selectionEntry[@name='Boltgun (3*)']", NS))


    def test_optimised_gait_is_restricted_to_canid_servitor_and_tech_adept_leader(self):
        gait_id = "a6c0a1e0-0001-4a01-8000-000000001426"
        gait = self.cat.find("./cat:sharedSelectionEntries/cat:selectionEntry[@id='%s']" % gait_id, NS)
        self.assertIsNotNone(gait)
        self.assertEqual(gait.attrib["name"], "Optimised Gait (1*)")
        equipment = self.cat.find(".//cat:selectionEntryGroup[@name='Equipment']", NS)
        self.assertIsNone(equipment.find("./cat:selectionEntries/cat:selectionEntry[@id='%s']" % gait_id, NS))
        expected = {
            "Canid": "a6c0a1e0-0001-4a01-8000-000000000700",
            "Servitor": "a6c0a1e0-0001-4a01-8000-000000000760",
            "Tech-Adept": "a6c0a1e0-0001-4a01-8000-000000000326",
        }
        for name, parent_id in expected.items():
            parent = self.cat.find(".//cat:selectionEntry[@id='%s']" % parent_id, NS)
            links = parent.findall("./cat:entryLinks/cat:entryLink", NS)
            self.assertTrue(any(link.attrib.get("targetId") == gait_id for link in links), name)
        allowed_parent_ids = set(expected.values())
        all_links = self.cat.findall(".//cat:entryLink[@targetId='%s']" % gait_id, NS)
        self.assertEqual({self.cat.find(".//cat:selectionEntry[@id='%s']" % parent_id, NS).attrib["id"] for parent_id in allowed_parent_ids}, allowed_parent_ids)
        self.assertEqual(len(all_links), 3)
        self.assertTrue(all(link.attrib.get("targetId") == gait_id for link in all_links))

    def test_reference_cost_types_remain_separate_from_authoritative_ep(self):
        names = {item.attrib["name"] for item in self.gst.findall(".//gst:costType", NS)}
        self.assertTrue({"EP", "Reference EP (provisional)", "Reference WP (provisional)"}.issubset(names))
        self.assertNotEqual(
            next(item.attrib["id"] for item in self.cat.findall("./cat:costTypes/cat:costType", NS) if item.attrib["name"] == "Reference EP (provisional)"),
            next(item.attrib["id"] for item in self.cat.findall("./cat:costTypes/cat:costType", NS) if item.attrib["name"] == "EP"),
        )

    def test_ep_starts_at_retinue_dv_and_provisional_cost_types_are_hidden(self):
        ep = next(item for item in self.cat.findall("./cat:costTypes/cat:costType", NS) if item.attrib["name"] == "EP")
        self.assertEqual(ep.attrib["defaultCostLimit"], "5")
        for name in ("Reference EP (provisional)", "Reference WP (provisional)"):
            item = next(item for item in self.cat.findall("./cat:costTypes/cat:costType", NS) if item.attrib["name"] == name)
            self.assertEqual(item.attrib["hidden"], "true")
            gst_item = next(item for item in self.gst.findall("./gst:costTypes/gst:costType", NS) if item.attrib["name"] == name)
            self.assertEqual(gst_item.attrib["hidden"], "true")

    def test_leader_does_not_show_unselected_ordo_or_background_rules(self):
        leader = self.cat.find(".//cat:selectionEntries/cat:selectionEntry[@name='Acolyte Leader']", NS)
        names = {rule.attrib.get("name") for rule in leader.findall("./cat:rules/cat:rule", NS)}
        self.assertNotIn("Ordo Malleus", names)
        self.assertNotIn("Ordo Xenos", names)
        self.assertNotIn("Ordo Hereticus", names)
        self.assertFalse(any(name and name.startswith("Background:") for name in names))
        self.assertIn("Acolyte Advancement", names)

    def test_ordo_and_background_rules_are_attached_to_their_own_choices(self):
        expected = {
            "Ordo Malleus": "Daemon Hunters",
            "Ordo Xenos": "Alien Hunters",
            "Ordo Hereticus": "Witch Hunters",
        }
        for name, phrase in expected.items():
            entry = self.cat.find(f".//cat:selectionEntry[@name='{name}']", NS)
            self.assertTrue(any(phrase in (rule.findtext("cat:description", namespaces=NS) or "") for rule in entry.findall("./cat:rules/cat:rule", NS)))
        pariah = self.cat.find(".//cat:selectionEntry[@name='Pariah']", NS)
        self.assertTrue(any("Untouchable" in (rule.findtext("cat:description", namespaces=NS) or "") for rule in pariah.findall("./cat:rules/cat:rule", NS)))

    def test_standard_follower_wargear_capacity_is_three_and_exceptions_unset(self):
        group = self.cat.find(".//cat:selectionEntryGroup[@name='Followers — provisional reference data']", NS)
        for name in ("Canid", "Hiver", "Ogryn", "Servitor", "Servo-skull"):
            entry = group.find(f"./cat:selectionEntries/cat:selectionEntry[@name='{name}']", NS)
            value = entry.find(".//cat:characteristic[@name='Wargear Capacity']", NS).text
            self.assertEqual(value, "3")
        for name in ("Off-Worlder", "Serviceman", "Gyrinx"):
            entry = group.find(f"./cat:selectionEntries/cat:selectionEntry[@name='{name}']", NS)
            value = entry.find(".//cat:characteristic[@name='Wargear Capacity']", NS).text
            self.assertTrue(value is None or value.strip() == "")

    def test_common_follower_rule_is_present(self):
        rules = self.cat.findall(".//cat:rule", NS)
        self.assertTrue(any(rule.attrib.get("name") == "Common Followers" for rule in rules))


if __name__ == "__main__":
    unittest.main()

