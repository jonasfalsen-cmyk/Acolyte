"""Static acceptance checks for the browser campaign prototype."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
HTML = ROOT / "creator" / "index.html"


class CreatorPrototypeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = HTML.read_text(encoding="utf-8")

    def test_campaign_workflows_are_present(self):
        for control in (
            "addFollower", "addCustomFollower", "recordGame",
            "downloadSave", "loadFile", "newSave", "operativeList",
            "retinueGearList", "gameHistory", "followerAwards",
        ):
            self.assertIn(f'id="{control}"', self.source)

    def test_campaign_save_and_persistent_browser_storage_are_present(self):
        self.assertIn("localStorage.setItem", self.source)
        self.assertIn("localStorage.getItem", self.source)
        self.assertIn('schema_version:"2.0.0"', self.source)
        self.assertIn("buildSave()", self.source)
        self.assertIn("followerXpAwards", self.source)
        self.assertIn('data-key="level"', self.source)

    def test_resource_ledgers_are_not_conflated(self):
        self.assertIn("followerCapacity:", self.source)
        self.assertIn("retinueEP:", self.source)
        self.assertIn("wargearCapacity:", self.source)
        self.assertIn("refWp", self.source)
        self.assertIn("wcCost", self.source)

    def test_leader_progression_thresholds_are_present(self):
        expected = "[0,25,50,100,150,200,275,350,425,500,600,700,800,900,1000,1150,1300,1450,1600,1800,2000]"
        self.assertIn(expected, self.source)
        self.assertIn("state.leader.level>=20?1:0", self.source)
        self.assertIn("state.leader.level>=10?1:0", self.source)

    def test_provisional_reference_data_is_not_claimed_as_authoritative(self):
        self.assertIn("provisional_reference", self.source)
        self.assertIn("draft_not_rules_validated", self.source)
        self.assertIn("Unclassified", self.source)

    def test_script_tags_are_present_and_closed(self):
        self.assertEqual(self.source.count("<script>"), self.source.count("</script>"))
        self.assertIn("<script>", self.source)


if __name__ == "__main__":
    unittest.main()
