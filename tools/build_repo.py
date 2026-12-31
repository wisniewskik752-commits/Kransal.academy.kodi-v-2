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
    xml_root = ET.Element("addons")
    for _, metadata in built:
        xml_root.append(ET.parse(metadata).getroot())
    xml_bytes = ET.tostring(xml_root, encoding="utf-8", xml_declaration=True)
    (DIST / "addons.xml").write_bytes(xml_bytes)
    (DIST / "addons.xml.md5").write_text(hashlib.md5(xml_bytes).hexdigest(), encoding="ascii")

    repository_zip = next(a for a, m in built if ET.parse(m).getroot().attrib["id"] == "repository.krasnalacademy")
    plugin_zip = next(a for a, m in built if ET.parse(m).getroot().attrib["id"] == "plugin.video.krasnalacademy")
    # Keep both installable ZIPs visible at the Pages root as well as in Kodi's datadir.
    shutil.copy2(repository_zip, DIST / repository_zip.name)
    shutil.copy2(plugin_zip, DIST / plugin_zip.name)
    shutil.copy2(ROOT / "krasnal.m3u", DIST / "krasnal.m3u")
    shutil.copy2(ROOT / "epg_sources.txt", DIST / "epg_sources.txt")
    (DIST / "index.html").write_text("""<!doctype html>
<html lang="pl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>KRASNAL ACADEMY</title></head>
<body><h1>KRASNAL ACADEMY</h1><p>Repozytorium dodatków Kodi.</p>
<h2>Instalacja</h2><ul>
<li><a href="repository.krasnalacademy-0.2.0.zip">ZIP repozytorium Kodi (najpierw zainstaluj ten plik)</a></li>
<li><a href="plugin.video.krasnalacademy-0.5.0.zip">ZIP dodatku KRASNAL ACADEMY - nasza telewizja</a></li>
</ul><h2>Pliki</h2><ul>
<li><a href="krasnal.m3u">Playlista M3U</a></li><li><a href="epg_sources.txt">Źródła EPG</a></li>
<li><a href="addons.xml">addons.xml</a></li><li><a href="addons.xml.md5">addons.xml.md5</a></li></ul></body></html>""", encoding="utf-8")
    print(f"Repository built in {DIST}")

if __name__ == "__main__":
    main()
