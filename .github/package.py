"""Create a build-free release directory from the tracked Compose template."""
from pathlib import Path
import shutil
import sys

image, destination = sys.argv[1:]
output = Path(destination)
output.mkdir()
template = Path("compose.yaml").read_text()
if template.count("    build: .\n") != 2:
    raise SystemExit("Expected runner and extension build definitions")
compose = template.replace("    build: .\n", f"    image: {image}\n")
(output / "docker-compose.yml").write_text(compose)
for filename in ("harness.py", "settings.py", "alternate.py", "Makefile", "README.md",
                 "THIRD_PARTY_NOTICES.md"):
    shutil.copyfile(filename, output / filename)
