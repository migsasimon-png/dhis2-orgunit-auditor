import unittest
from auditor import audit_org_units


class TestAuditOrgUnits(unittest.TestCase):
    def test_detects_wrong_level_missing_group_and_duplicates(self):
        sample = [
            {
                "id": "ou1",
                "name": "Central Hospital",
                "level": 4,
                "organisationUnitGroups": [{"code": "HEALTH_FACILITY"}],
            },
            {
                "id": "ou2",
                "name": "Central Hospital",
                "level": 5,
                "organisationUnitGroups": [],
            },
            {
                "id": "ou3",
                "name": "Rural Clinic",
                "level": 5,
                "organisationUnitGroups": [{"code": "HEALTH_FACILITY"}],
            },
        ]
        res = audit_org_units(sample, expected_facility_level=5, required_group_code="HEALTH_FACILITY")
        self.assertEqual(res["total"], 3)
        self.assertEqual(len(res["wrong_level_facilities"]), 1)
        self.assertEqual(res["wrong_level_facilities"][0]["id"], "ou1")
        self.assertEqual(len(res["missing_required_group"]), 1)
        self.assertEqual(res["missing_required_group"][0]["id"], "ou2")
        self.assertIn("central hospital", res["duplicate_names"])


if __name__ == "__main__":
    unittest.main()
