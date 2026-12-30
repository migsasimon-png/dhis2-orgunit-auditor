import argparse
import json
from collections import defaultdict
from typing import Any, Dict, List


def audit_org_units(
    org_units: List[Dict[str, Any]],
    expected_facility_level: int = 5,
    required_group_code: str = "HEALTH_FACILITY",
) -> Dict[str, Any]:
    """Audit DHIS2 org units for level anomalies, duplicates, and missing group assignments."""
    by_name: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    wrong_level: List[Dict[str, Any]] = []
    missing_group: List[Dict[str, Any]] = []

    for ou in org_units:
        name = (ou.get("name") or "").strip()
        level = ou.get("level")
        groups = {g.get("code") for g in ou.get("organisationUnitGroups", []) if g.get("code")}
        if name:
            by_name[name.lower()].append(ou)

        if required_group_code in groups and level != expected_facility_level:
            wrong_level.append({"id": ou.get("id"), "name": name, "level": level})

        if level == expected_facility_level and required_group_code not in groups:
            missing_group.append({"id": ou.get("id"), "name": name, "level": level})

    duplicates = {
        k: [{"id": x.get("id"), "level": x.get("level")} for x in v]
        for k, v in by_name.items()
        if len(v) > 1
    }

    return {
        "total": len(org_units),
        "wrong_level_facilities": wrong_level,
        "missing_required_group": missing_group,
        "duplicate_names": duplicates,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Audit DHIS2 Organisation Unit hierarchy JSON.")
    parser.add_argument("--file", required=True, help="Path to DHIS2 organisationUnits JSON export")
    parser.add_argument("--expected-facility-level", type=int, default=5)
    parser.add_argument("--required-group", default="HEALTH_FACILITY")
    args = parser.parse_args()

    with open(args.file, "r", encoding="utf-8") as fh:
        payload = json.load(fh)

    units = payload.get("organisationUnits", payload if isinstance(payload, list) else [])
    report = audit_org_units(units, args.expected_facility_level, args.required_group)
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
