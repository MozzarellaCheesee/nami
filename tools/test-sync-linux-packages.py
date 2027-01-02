#!/usr/bin/env python3
"""Unit tests for tools/sync-linux-packages.py."""

from __future__ import annotations

import importlib.util
import json
import shutil
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "tools" / "sync-linux-packages.py"

spec = importlib.util.spec_from_file_location("sync_linux_packages", SCRIPT)
assert spec and spec.loader
sync_mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sync_mod)


class SyncLinuxPackagesTest(unittest.TestCase):
    def test_to_arch_pkgver(self) -> None:
        cases = {
            "1.4.7": "1.4.7",
            "0.0.4-beta": "0.0.4beta",
            "0.0.4-beta.2": "0.0.4beta2",
            "2.0.0-rc.1": "2.0.0rc1",
            "1.0.0-alpha": "1.0.0alpha",
            "1.0.0-alpha.3": "1.0.0alpha3",
        }
        for raw, expected in cases.items():
            with self.subTest(raw=raw):
                self.assertEqual(sync_mod.to_arch_pkgver(raw), expected)

    def test_sync_check_mutate_and_resync(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            troot = Path(tmp)
            shutil.copytree(ROOT / "packaging", troot / "packaging")
            releases_path = troot / "packaging" / "nix" / "releases.json"

            # Initial sync must succeed and make --check pass cleanly.
            sync_mod.sync_all(troot, releases_path, "2027-01-02", check_only=False)
            self.assertEqual(sync_mod.sync_all(troot, releases_path, "2027-01-02", check_only=True), [])

            # Mutate versions and SHA-256 values across all three targets.
            data = json.loads(releases_path.read_text(encoding="utf-8"))
            data["nami"]["tag"] = "v1.5.0"
            data["nami"]["version"] = "1.5.0"
            data["nami"]["assets"]["x86_64-linux"] = {
                "name": "nami_1.5.0_amd64.deb",
                "sha256": "a" * 64,
            }
            data["shiosai"]["tag"] = "shiosai-v0.0.5-beta.2"
            data["shiosai"]["version"] = "0.0.5-beta.2"
            data["shiosai"]["assets"]["aarch64-linux"] = {
                "name": "Shiosai-0.0.5-beta.2-linux-arm64.deb",
                "sha256": "b" * 64,
            }
            data["nami-server"]["tag"] = "server-v1.4.9"
            data["nami-server"]["version"] = "1.4.9"
            data["nami-server"]["assets"]["x86_64-linux"] = {
                "name": "nami-server-linux-x86_64.tar.gz",
                "sha256": "c" * 64,
            }
            releases_path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8", newline="\n")

            stale = sync_mod.sync_all(troot, releases_path, "2027-01-02", check_only=True)
            self.assertTrue(len(stale) > 0, "Expected --check to detect stale files")

            sync_mod.sync_all(troot, releases_path, "2027-01-02", check_only=False)
            self.assertEqual(sync_mod.sync_all(troot, releases_path, "2027-01-02", check_only=True), [])

            # Verify AUR PKGBUILD & .SRCINFO updates and unique server tarball filename.
            shiosai_pkgbuild = (troot / "packaging/aur/shiosai-bin/PKGBUILD").read_text(encoding="utf-8")
            self.assertIn("pkgver=0.0.5beta2", shiosai_pkgbuild)
            self.assertIn("_pkgver=0.0.5-beta.2", shiosai_pkgbuild)
            self.assertIn("b" * 64, shiosai_pkgbuild)

            shiosai_srcinfo = (troot / "packaging/aur/shiosai-bin/.SRCINFO").read_text(encoding="utf-8")
            self.assertIn("pkgver = 0.0.5beta2", shiosai_srcinfo)
            self.assertIn("Shiosai-0.0.5-beta.2-linux-arm64.deb", shiosai_srcinfo)

            server_srcinfo = (troot / "packaging/aur/nami-server-bin/.SRCINFO").read_text(encoding="utf-8")
            self.assertIn(
                "nami-server-linux-x86_64-1.4.9.tar.gz::https://github.com/MozzarellaCheesee/nami/releases/download/server-v1.4.9/nami-server-linux-x86_64.tar.gz",
                server_srcinfo,
            )
            self.assertIn("c" * 64, server_srcinfo)

            # Verify Flathub manifest & metainfo updates and portal-free finish-args.
            fp_nami = (troot / "packaging/flatpak/ru.nami_music.Nami/ru.nami_music.Nami.yml").read_text(encoding="utf-8")
            self.assertIn("releases/download/v1.5.0/nami_1.5.0_amd64.deb", fp_nami)
            self.assertIn("sha256: " + "a" * 64, fp_nami)
            self.assertNotIn("org.freedesktop.portal.", fp_nami)

            fp_shiosai = (troot / "packaging/flatpak/ru.nami_music.Shiosai/ru.nami_music.Shiosai.yml").read_text(encoding="utf-8")
            self.assertIn("releases/download/shiosai-v0.0.5-beta.2/Shiosai-0.0.5-beta.2-linux-arm64.deb", fp_shiosai)
            self.assertIn("sha256: " + "b" * 64, fp_shiosai)
            self.assertNotIn("org.freedesktop.portal.", fp_shiosai)

            # Verify AppStream XML keeps old release and prepends new one (native + Flathub).
            for xml_rel, expected_ver, prev_ver, expected_slug in (
                ("packaging/linux/ru.nami.desktop.metainfo.xml", "1.5.0", "1.4.7", "1.5.0"),
                ("packaging/flatpak/ru.nami_music.Nami/ru.nami_music.Nami.metainfo.xml", "1.5.0", "1.4.7", "1.5.0"),
                ("packaging/flatpak/ru.nami_music.Shiosai/ru.nami_music.Shiosai.metainfo.xml", "0.0.5-beta.2", "0.0.4-beta", "0.0.5-shiosai-beta.2"),
            ):
                tree = ET.parse(troot / xml_rel)
                releases_els = tree.findall("./releases/release")
                versions = [el.attrib["version"] for el in releases_els]
                self.assertEqual(versions[0], expected_ver, xml_rel)
                self.assertIn(prev_ver, versions, xml_rel)
                url_el = releases_els[0].find("url")
                self.assertIsNotNone(url_el, xml_rel)
                self.assertEqual(url_el.text, f"https://nami-music.ru/updates/{expected_slug}/", xml_rel)

            # Verify strict LF endings across all generated files.
            for p in (troot / "packaging").rglob("*"):
                if p.is_file():
                    self.assertNotIn(b"\r\n", p.read_bytes(), f"CRLF found in {p}")


if __name__ == "__main__":
    unittest.main()
