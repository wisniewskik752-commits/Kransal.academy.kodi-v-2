from pathlib import Path
import hashlib
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import build_repo

ADDONS = ("plugin.video.krasnalacademy", "repository.krasnalacademy")


class RepositoryTests(unittest.TestCase):
    def test_addon_xml_is_valid_and_ids_match_directories(self):
        for addon_id in ADDONS:
            with self.subTest(addon=addon_id):
                metadata = ET.parse(ROOT / addon_id / "addon.xml").getroot()
                self.assertEqual(metadata.tag, "addon")
                self.assertEqual(metadata.attrib.get("id"), addon_id)
                self.assertTrue(metadata.attrib.get("version"))

    def test_plugin_entry_point_exists_and_compiles(self):
        entry = ROOT / "plugin.video.krasnalacademy" / "main.py"
        self.assertTrue(entry.is_file())
        compile(entry.read_text(encoding="utf-8"), str(entry), "exec")

    def test_m3u_and_epg_sources_exist(self):
        playlist = ROOT / "krasnal.m3u"
        bundled = ROOT / "plugin.video.krasnalacademy" / "resources" / "krasnal.m3u"
        epg = ROOT / "epg_sources.txt"
        self.assertTrue(playlist.is_file())
        self.assertEqual(playlist.read_text(encoding="utf-8"), bundled.read_text(encoding="utf-8"))
        self.assertIn("#EXTM3U", playlist.read_text(encoding="utf-8"))
        self.assertIn("https://epg.ovh/pl.xml", epg.read_text(encoding="utf-8"))

    def test_repository_builder_creates_valid_indexes_and_archives(self):
        original_dist = build_repo.DIST
        with tempfile.TemporaryDirectory() as tmp:
            try:
                build_repo.DIST = Path(tmp) / "dist"
                build_repo.main()
                dist = build_repo.DIST
                plugin_version = ET.parse(ROOT / "plugin.video.krasnalacademy" / "addon.xml").getroot().attrib["version"]
                index = dist / "addons.xml"
                checksum = dist / "addons.xml.md5"
                self.assertTrue(index.is_file())
                self.assertTrue(checksum.is_file())
                index_bytes = index.read_bytes()
                self.assertEqual(checksum.read_text(encoding="ascii"), hashlib.md5(index_bytes).hexdigest())
                indexed = ET.fromstring(index_bytes)
                indexed_ids = {node.attrib["id"] for node in indexed.findall("addon")}
                self.assertEqual(indexed_ids, set(ADDONS))
                for addon_id in ADDONS:
                    metadata = ET.parse(ROOT / addon_id / "addon.xml").getroot()
                    version = metadata.attrib["version"]
                    archive = dist / "zips" / addon_id / f"{addon_id}-{version}.zip"
                    self.assertTrue(archive.is_file(), str(archive))
                    with zipfile.ZipFile(archive) as package:
                        names = set(package.namelist())
                        self.assertIn(f"{addon_id}/addon.xml", names)
                        if addon_id == "plugin.video.krasnalacademy":
                            self.assertIn(f"{addon_id}/main.py", names)
                            self.assertIn(f"{addon_id}/resources/krasnal.m3u", names)
                plugin_root_zip = dist / f"plugin.video.krasnalacademy-{plugin_version}.zip"
                repository_zip = dist / "repository.krasnalacademy-0.2.0.zip"
                self.assertTrue(plugin_root_zip.is_file())
                self.assertTrue(repository_zip.is_file())
                with zipfile.ZipFile(plugin_root_zip) as package:
                    self.assertIn("plugin.video.krasnalacademy/addon.xml", package.namelist())
                    self.assertIn("plugin.video.krasnalacademy/main.py", package.namelist())
                with zipfile.ZipFile(repository_zip) as package:
                    self.assertIn("repository.krasnalacademy/addon.xml", package.namelist())
                self.assertTrue((dist / "krasnal.m3u").is_file())
                self.assertTrue((dist / "epg_sources.txt").is_file())
                self.assertTrue((dist / ".nojekyll").is_file())
                zip_index = (dist / "zips" / "index.html").read_text(encoding="utf-8")
                self.assertIn("repository.krasnalacademy-0.2.0.zip", zip_index)
                self.assertIn(f"plugin.video.krasnalacademy-{plugin_version}.zip", zip_index)
                landing = (dist / "index.html").read_text(encoding="utf-8")
                self.assertIn("repository.krasnalacademy-0.2.0.zip", landing)
                self.assertIn("nie udostępnia listy katalogu", landing)
                self.assertIn("Pobierz ZIP repozytorium", landing)
                self.assertIn(f"plugin.video.krasnalacademy-{plugin_version}.zip", landing)
                self.assertIn("krasnal.m3u", landing)
            finally:
                build_repo.DIST = original_dist


if __name__ == "__main__":
    unittest.main()
