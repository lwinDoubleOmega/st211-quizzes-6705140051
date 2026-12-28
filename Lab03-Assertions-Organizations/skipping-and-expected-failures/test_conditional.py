from pathlib import Path
import pytest


hosts = Path("/etc/hosts")


@pytest.mark.skipif(not hosts.is_file(), reason="No hosts file on this system")
def test_hosts_file():
    assert hosts.read_bytes().strip()
