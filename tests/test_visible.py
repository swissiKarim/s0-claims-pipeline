import json
import subprocess
import sys
from pathlib import Path


def test_happy_path(tmp_path: Path):
    inp = tmp_path / "in.csv"
    out = tmp_path / "out.json"
    inp.write_text(
        "claim_id,product,amount_eur\n"
        "c1,HAFTPFLICHT,100.0\n"
        "c2,KASKO,50.5\n",
        encoding="utf-8",
    )
    r = subprocess.run(
        [sys.executable, "-m", "claims_pipeline", "run", "--input", str(inp), "--output", str(out)],
        cwd=Path(__file__).resolve().parents[1],
        capture_output=True,
        text=True,
    )
    assert r.returncode == 0, r.stderr
    data = json.loads(out.read_text(encoding="utf-8"))
    assert data["claim_count"] == 2
    assert data["by_product"]["HAFTPFLICHT"] == 100.0
    assert data["by_product"]["KASKO"] == 50.5
