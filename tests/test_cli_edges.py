import json
from openapi_diff.cli import main

SPEC = {"openapi": "3.0.0", "paths": {}}


def test_bom_spec_and_nested_output(tmp_path):
    old = tmp_path / "old.json"
    new = tmp_path / "new.json"
    old.write_text(json.dumps(SPEC), encoding="utf-8-sig")
    new.write_text(json.dumps(SPEC), encoding="utf-8")
    out = tmp_path / "nested" / "report.txt"
    assert main([str(old), str(new), "--output", str(out)]) == 0
    assert out.exists()
