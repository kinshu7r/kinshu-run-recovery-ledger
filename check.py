from pathlib import Path
import json
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent


def invoke(path):
    return subprocess.run(
        [sys.executable, "-B", str(ROOT / "scripts/run.py"), str(path)],
        capture_output=True, text=True, check=False,
    )


response = invoke(ROOT / "example.json")
if response.returncode:
    raise RuntimeError(response.stderr)
output = json.loads(response.stdout)
assert [row['action'] for row in output['steps']] == ['skip', 'reconcile', 'blocked']
assert output['steps'][2]['blocked_by'] == 'send-client-email'
with tempfile.TemporaryDirectory() as directory:
    invalid = Path(directory) / "invalid.json"
    invalid.write_text("[]", encoding="utf-8")
    result = invoke(invalid)
    assert result.returncode == 2 and "JSON object" in result.stderr
    invalid.write_text("{}", encoding="utf-8")
    result = invoke(invalid)
    assert result.returncode == 2 and "Input error:" in result.stderr
    def test_case(job, error=None):
        invalid.write_text(json.dumps(job), encoding="utf-8")
        result = invoke(invalid)
        if error:
            assert result.returncode == 2 and error in result.stderr, result
            return None
        assert result.returncode == 0, result.stderr
        return json.loads(result.stdout)

    job = json.loads((ROOT / "example.json").read_text(encoding="utf-8"))
    job["steps"].append(job["steps"][0])
    test_case(job, "unique and nonempty")

print("Example, invalid input and edge case passed")
