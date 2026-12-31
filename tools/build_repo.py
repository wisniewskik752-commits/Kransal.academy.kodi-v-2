#!/usr/bin/env python3
"""Build Kodi add-on ZIPs and a browsable GitHub Pages repository."""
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
    return archive, addon_dir / "addon.xml"


def main():
    if DIST.exists():
        shutil.rmtree(DIST)
    (DIST / "zips").mkdir(parents=True)

    built = [zip_addon(addon_id) for addon_id in ADDONS]
    roots = [metadata for _, metadata in built]

    xml_root = ET.Element("addons")
    for path in roots:
        xml_root.append(ET.parse(path).getroot())
    xml_bytes = ET.tostring(xml_root, encoding="utf-8", xml_declaration=True)
    (DIST / "addons.xml").write_bytes(xml_bytes)
    (DIST / "addons.xml.md5").write_text(
        hashlib.md5(xml_bytes).hexdigest(), encoding="ascii"
    )

    # Put the repository installer ZIP in the Pages root so Kodi's file
    # browser can select it directly after adding the Pages URL as a source.
    repo_zip = next(
        archive for archive, metadata in built
        if ET.parse(metadata).getroot().attrib["id"] == "repository.krasnalacademy"
    )
    root_zip = DIST / repo_zip.name
    shutil.copy2(repo_zip, root_zip)

    (DIST / "index.html").write_text(
        """<!doctype html>
<html lang="pl">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>KRASNAL ACADEMY - repozytorium Kodi</title></head>
<body>
<h1>KRASNAL ACADEMY</h1>
<p>Repozytorium dodatków Kodi.</p>
<ul>
<li><a href="repository.krasnalacademy-0.2.0.zip">Zainstaluj repozytorium KRASNAL ACADEMY (ZIP)</a></li>
<li><a href="addons.xml">Katalog dodatków (addons.xml)</a></li>
<li><a href="addons.xml.md5">Suma kontrolna</a></li>
<li><a href="zips/">Pakiety dodatków</a></li>
</ul>
</body></html>
""",
        encoding="utf-8",
    )
    print(f"Repository built in {DIST}")


if __name__ == "__main__":
    main()
