import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("contracts", ROOT / "scripts/validate-contracts.py")
contracts = importlib.util.module_from_spec(spec)
spec.loader.exec_module(contracts)


def test_membership_is_independent_of_schema_shape():
    catalog = contracts.load_yaml_or_json(ROOT / "catalog/engines.yaml")
    handoff = contracts.load_yaml_or_json(ROOT / "docs/kaizen/2026-11-29-data-science-text-analytics-production-ml/queue-handoff.json")
    assert not contracts.validate_handoff_owners(handoff, catalog)
    for ids in ([], ["unavailable-owner"], ["chwezi-dev-engine", "chwezi-dev-engine"]):
        invalid = dict(handoff, engines=[{"id": name, "reason": "trial"} for name in ids])
        assert contracts.validate_handoff_owners(invalid, catalog)


def test_registered_pending_owner_is_not_ready():
    catalog = {"engines": [{"id": "repair-ops", "integration": {"status": "pending"}}]}
    proposed = {"engines": [{"id": "repair-ops"}]}
    assert contracts.validate_handoff_owners(proposed, catalog)
