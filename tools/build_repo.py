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
    plugin_version = ET.parse(ROOT / "plugin.video.krasnalacademy" / "addon.xml").getroot().attrib["version"]
    repository_version = ET.parse(ROOT / "repository.krasnalacademy" / "addon.xml").getroot().attrib["version"]
    # Keep both installable ZIPs visible at the Pages root as well as in Kodi's datadir.
    shutil.copy2(repository_zip, DIST / repository_zip.name)
    shutil.copy2(plugin_zip, DIST / plugin_zip.name)
    shutil.copy2(ROOT / "krasnal.m3u", DIST / "krasnal.m3u")
    shutil.copy2(ROOT / "epg_sources.txt", DIST / "epg_sources.txt")
    # GitHub Pages does not generate directory listings; Kodi needs an HTML
    # index containing links to downloadable add-on archives.
    zip_links = []
    for archive, _ in built:
        zip_links.append(f'<li><a href="{archive.name}">{archive.name}</a></li>')
    (DIST / "zips" / "index.html").write_text(
        "<!doctype html><html lang='pl'><meta charset='utf-8'><title>KRASNAL ACADEMY ZIPs</title><body><h1>KRASNAL ACADEMY</h1><ul>"
        + "".join(zip_links) + "</ul></body></html>", encoding="utf-8"
    )
    (DIST / ".nojekyll").write_text("", encoding="utf-8")
    (DIST / "index.html").write_text("""<!doctype html>
<html lang="pl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>KRASNAL ACADEMY</title>
<style>
:root{color-scheme:dark}body{margin:0;background:#101522;color:#f4f6fb;font:16px system-ui,sans-serif}
main{max-width:760px;margin:40px auto;padding:24px}h1{font-size:2rem;color:#79e0bd}
p{line-height:1.6;color:#cbd3e1}.card{background:#1b2638;border:1px solid #34445d;border-radius:16px;padding:20px;margin:18px 0}
a{display:block;background:#247c68;color:white;text-decoration:none;padding:15px 18px;border-radius:10px;margin:12px 0;font-weight:700}
a.secondary{background:#34445d}.note{font-size:.92rem;color:#cbd3e1}
</style>
</head>
<body><main>
<h1>KRASNAL ACADEMY</h1>
<p>Oficjalne pliki instalacyjne dodatków Kodi.</p>
<section class="card">
<h2>1. Pobierz repozytorium Kodi</h2>
<p>Otwórz ten link w przeglądarce telefonu i pobierz plik ZIP. Nie dodawaj adresu tej strony jako źródła plików w Kodi, ponieważ GitHub Pages nie udostępnia listy katalogu.</p>
<a href="repository.krasnalacademy-0.2.0.zip" download>Pobierz ZIP repozytorium 0.2.0</a>\n<a class="secondary" href="https://raw.githubusercontent.com/wisniewskik752-commits/Kransal.academy.kodi-v-2/main/repository.krasnalacademy/repository.krasnalacademy-0.2.0.zip">Zapasowy link ZIP repozytorium</a>
<p class="note">W Kodi wybierz: Dodatki → Instaluj z pliku ZIP → Download → repository.krasnalacademy-0.2.0.zip.</p>
</section>
<section class="card">
<h2>2. Zainstaluj dodatek TV</h2>
<p>Po zainstalowaniu repozytorium otwórz je w Kodi i zainstaluj KRASNAL ACADEMY TV. Możesz też pobrać dodatek bezpośrednio:</p>
<a class="secondary" href="plugin.video.krasnalacademy-0.5.0.zip" download>Pobierz ZIP dodatku TV 0.5.0</a>\n<a class="secondary" href="https://raw.githubusercontent.com/wisniewskik752-commits/Kransal.academy.kodi-v-2/main/plugin.video.krasnalacademy/plugin.video.krasnalacademy-0.5.0.zip">Zapasowy link ZIP dodatku TV</a>
</section>
<section class="card">
<h2>Pliki dodatkowe</h2>
<a class="secondary" href="krasnal.m3u">Playlista M3U</a>
<a class="secondary" href="epg_sources.txt">Źródła EPG</a>
<a class="secondary" href="addons.xml">Lista dodatków (addons.xml)</a>
</section>
</main></body></html>""".replace("plugin.video.krasnalacademy-0.5.0.zip", plugin_zip.name).replace("repository.krasnalacademy-0.2.0.zip", repository_zip.name), encoding="utf-8")
    print(f"Repository built in {DIST}")

if __name__ == "__main__":
    main()
