#!/usr/bin/env python3
"""Build Kodi addon ZIPs and repository index for GitHub Pages."""
from pathlib import Path
import hashlib
import shutil
import zipfile
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
ADDONS = ["plugin.video.krasnalacademy", "repository.krasnalacademy"]

def zip_addon(addon_id):
    addon_dir = ROOT / addon_id
    meta = ET.parse(addon_dir / "addon.xml").getroot()
    version = meta.attrib["version"]
    target_dir = DIST / "zips" / addon_id
    target_dir.mkdir(parents=True, exist_ok=True)
    archive = target_dir / f"{addon_id}-{version}.zip"
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as zf:
        for path in addon_dir.rglob("*"):
            if path.is_file() and "__pycache__" not in path.parts:
                zf.write(path, path.relative_to(ROOT))
    return addon_dir / "addon.xml"

def main():
    if DIST.exists():
        shutil.rmtree(DIST)
    (DIST / "zips").mkdir(parents=True)
    roots = [zip_addon(addon_id) for addon_id in ADDONS]
    root = ET.Element("addons")
    for path in roots:
        root.append(ET.parse(path).getroot())
    xml = ET.tostring(root, encoding="utf-8", xml_declaration=True)
    (DIST / "addons.xml").write_bytes(xml)
    (DIST / "addons.xml.md5").write_text(hashlib.md5(xml).hexdigest(), encoding="ascii")
    print(f"Repository built in {DIST}")

if __name__ == "__main__":
    main()
