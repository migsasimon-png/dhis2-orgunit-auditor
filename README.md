# DHIS2 Org-Unit Hierarchy Auditor

A zero-dependency Python 3 CLI for auditing DHIS2 Organisation Unit trees, catching common hierarchy misconfigurations that hide facilities from level-based UI pickers:

- Detects facilities placed at the wrong hierarchy level (e.g., Level 4 instead of Level 5 under a Ward).
- Finds duplicate facility names across districts or missing required `organisationUnitGroups` / `programs`.
- Supports offline JSON export auditing as well as live DHIS2 Web API queries.

## Usage
```bash
python auditor.py --file org_units.json --expected-facility-level 5 --required-group HEALTH_FACILITY
```

## Run Tests
```bash
python -m unittest discover -s tests
```
