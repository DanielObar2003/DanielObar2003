"""Validate the profile README and local SVG assets without external dependencies."""
from pathlib import Path
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"

def require(condition: bool, message: str) -> None:
    if not condition:
        raise SystemExit(f"FAIL: {message}")
    print(f"PASS: {message}")

text = README.read_text(encoding="utf-8")
required_sections = [
    "## About",
    "## GitHub analytics",
    "## Featured projects",
    "## Developer journey",
    "## Technical toolkit",
    "## Self-development roadmap",
    "## Connect with me",
]
for section in required_sections:
    require(section in text, f"README contains {section}")

require("DanielObar2003" in text, "profile username is present")
require("linkedin.com/in/daniel-obar" in text, "LinkedIn contact link is present")
require("obardaniel6@gmail.com" in text, "email contact link is present")

local_assets = re.findall(r'<img[^>]+src=["\']([^"\']+\.svg)["\']', text)
for asset in local_assets:
    if asset.startswith(("https://", "http://")):
        continue
    path = ROOT / asset
    require(path.is_file(), f"README asset exists: {asset}")
    ET.parse(path)
    require(True, f"README SVG is valid XML: {asset}")

for path in (ROOT / "assets").glob("*.svg"):
    ET.parse(path)
    require(True, f"SVG parses: {path.relative_to(ROOT)}")

require("Platane/snk/svg-only@v3" in (ROOT / ".github/workflows/snake.yml").read_text(), "snake workflow uses the contribution generator")
require("profile-quality.yml" in text, "README links the profile quality workflow")
print("Profile validation completed successfully.")
