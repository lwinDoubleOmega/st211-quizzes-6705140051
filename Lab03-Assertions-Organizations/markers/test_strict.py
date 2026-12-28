from pathlib import Path
import subprocess
import sys


def test_strict_markers_reject_unknown_marker():
    example = Path(__file__).with_name("bad_marker_example.py")
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "--strict-markers", "--collect-only", str(example)],
        capture_output=True, text=True
    )
    assert result.returncode == 2
    assert "nonexistent_marker" in result.stdout
