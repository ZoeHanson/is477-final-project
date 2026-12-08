from pathlib import Path
from urllib.parse import quote
from urllib.request import urlopen
import hashlib

version = "aa994a59717f81a96b8073d17123d96a35cf9719"
base_url = f"https://raw.githubusercontent.com/shafeez199/is477-final-project/{version}/"

files = {
    "IMF raw data.csv": "523d64ed4d3088205ee14fffec1f2e917c5d4e2252445f6402dde27f4bcd3ff6",
    "OECD Raw data.csv": "dba82ea6b10cc93fa3c1e9f5a876e579779999987978118d0d98ccce3ce7a9e0",
    "World Bank Group Raw data.csv": "b2f0ed860ae85f0dce800ee38a26b1c92715df458233b3648126586782369869"
}

folder = Path("build/raw")
folder.mkdir(parents=True, exist_ok=True)

for name, expected_hash in files.items():
    with urlopen(base_url + quote(name), timeout=60) as response:
        contents = response.read()

    actual_hash = hashlib.sha256(contents).hexdigest()

    if actual_hash != expected_hash:
        raise ValueError(f"Checksum failed for {name}")

    (folder / name).write_bytes(contents)
    print(f"Downloaded and verified {name}")
