"""Validate the public offline evidence record format, not the STASYS runtime."""
import json
from pathlib import Path
from copy import deepcopy
from jsonschema import Draft202012Validator, ValidationError

root = Path(__file__).resolve().parents[1]
schema = json.loads((root / "schemas/review-0.2.schema.json").read_text(encoding="utf-8"))
Draft202012Validator.check_schema(schema)
validator = Draft202012Validator(schema)
records = [json.loads(line) for line in (root / "examples/review-0.2.jsonl").read_text(encoding="utf-8").splitlines()]
for record in records:
    validator.validate(record)
components = {"tmc", "drc", "morphic_vision", "morphic_navigation", "morphic_ai", "guardian_veil", "stasysos"}
assert {r["component"] for r in records} == components
cases = {}
for r in records:
    cases.setdefault((r["component"], r["case_id"]), []).append(r)
for case in cases.values():
    assert [r["kind"] for r in case] == ["input", "output", "independent_observation"]
    assert [r["seq"] for r in case] == list(range(len(case)))
    assert [r["time_ms"] for r in case] == sorted(r["time_ms"] for r in case)
    assert len({r["source_id"] for r in case}) == 3

def reject(original, mutate):
    candidate = deepcopy(original)
    mutate(candidate)
    try:
        validator.validate(candidate)
    except ValidationError:
        return
    raise AssertionError("Invalid example accepted")

reject(records[0], lambda r: r.pop("source_id"))
reject(records[0], lambda r: r.update(seq=-1))
reject(records[0], lambda r: r.update(validity="unknown"))
reject(records[0], lambda r: r.update(schema="stasys-review/9.9"))
reject(records[0], lambda r: r["data"].update(fixture_observation_count="2"))
reject(records[1], lambda r: r["data"].update(disposition="unknown"))
reject(records[1], lambda r: r["data"].update(unexpected_payload="rejected"))
reject(records[1], lambda r: r["data"].update(recorded_proposal_labels=[1]))
reject(records[2], lambda r: r["data"].update(criterion_met="true"))
reject(records[-2], lambda r: r["data"].update(compared_record_count=-1))
print(f"OFFLINE_REVIEW_SCHEMA_PASS: {len(records)} examples, {len(cases)} component cases, 10 negative controls")
