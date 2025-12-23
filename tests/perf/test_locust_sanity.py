import subprocess
import pytest
from pathlib import Path

@pytest.mark.perf
def test_locust_sanity():
    """
    Runs a short Locust test headlessly to verify the script is valid.
    """
    locustfile = Path(__file__).parents[2] / "frameworks" / "perf" / "locustfile.py"
    
    # Run locust in headless mode for 1 user, 1 second, just to check for errors
    cmd = [
        "locust",
        "-f", str(locustfile),
        "--headless",
        "-u", "1",
        "-r", "1",
        "-t", "1s"
    ]
    
    # We use subprocess here to trigger the CLI tool. 
    # In a real pipeline this might be a separate stage, but this is good for sanity checking.
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    if result.returncode != 0:
        pytest.fail(f"Locust sanity check failed:\n{result.stderr}")
    else:
        print("Locust sanity check passed.")
