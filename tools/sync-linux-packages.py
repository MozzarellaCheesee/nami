#!/usr/bin/env python3
"""Synchronize Linux packaging metadata (AUR, Flatpak, AppStream) from packaging/nix/releases.json.

Pure Python 3 standard library, deterministic LF output.
Usage:
    python3 tools/sync-linux-packages.py [--releases PATH] [--root PATH] [--date YYYY-MM-DD] [--check]
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Dict, List, Tuple

GITHUB_REPO = "MozzarellaCheesee/nami"
RELEASE_DL_ROOT = f"https://github.com/{GITHUB_REPO}/releases/download"
SITE_URL = "https://nami-music.ru/"


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def to_arch_pkgver(ver: str) -> str:
    """Convert semver string to a pacman-vercmp-friendly pkgver without epoch bumps.

    Examples:
        1.4.7       -> 1.4.7
        0.0.4-beta  -> 0.0.4beta
        0.0.4-beta.2 -> 0.0.4beta2
        2.0.0-rc.1  -> 2.0.0rc1
        1.0.0-alpha -> 1.0.0alpha
    """
    return re.sub(r"-(alpha|beta|rc)\.?(\d*)", r"\1\2", ver).replace("-", ".")


def read_lf_bytes(path: Path) -> bytes:
    return path.read_bytes().replace(b"\r\n", b"\n")


def read_lf_text(path: Path) -> str:
    return read_lf_bytes(path).decode("utf-8")


def format_srcinfo(
    pkgname: str,
    pkgdesc: str,
    pkgver: str,
    pkgrel: int,
    url: str,
    arch: List[str],
    licenses: List[str],
    depends: List[str],
    optdepends: List[str],
    provides: List[str],
    conflicts: List[str],
    options: List[str],
    source: List[str],
    sha256sums: List[str],
    arch_sources: Dict[str, Tuple[str, str]],
    backup: List[str] | None = None,
    noextract: List[str] | None = None,
) -> str:
    lines: List[str] = [f"pkgbase = {pkgname}"]
    lines.append(f"\tpkgdesc = {pkgdesc}")
    lines.append(f"\tpkgver = {pkgver}")
    lines.append(f"\tpkgrel = {pkgrel}")
    lines.append(f"\turl = {url}")
    for a in arch:
        lines.append(f"\tarch = {a}")
    for lic in licenses:
        lines.append(f"\tlicense = {lic}")
    for dep in depends:
        lines.append(f"\tdepends = {dep}")
    for opt in optdepends:
        lines.append(f"\toptdepends = {opt}")
    for prov in provides:
        lines.append(f"\tprovides = {prov}")
    for conf in conflicts:
        lines.append(f"\tconflicts = {conf}")
    if noextract:
        for n in noextract:
            lines.append(f"\tnoextract = {n}")
    for o in options:
        lines.append(f"\toptions = {o}")
    if backup:
        for b in backup:
            lines.append(f"\tbackup = {b}")
    for s in source:
        lines.append(f"\tsource = {s}")
    for h in sha256sums:
        lines.append(f"\tsha256sums = {h}")
    for a in arch:
        src_url, src_sha = arch_sources[a]
        lines.append(f"\tsource_{a} = {src_url}")
        lines.append(f"\tsha256sums_{a} = {src_sha}")
    lines.append("")
    lines.append(f"pkgname = {pkgname}")
    return "\n".join(lines) + "\n"


def update_url_slug(key: str, version: str) -> str:
    if key != "shiosai":
        return version
    if "-" not in version:
        return f"{version}-shiosai"
    base, pre = version.split("-", 1)
    return version if "shiosai" in pre else f"{base}-shiosai-{pre}"


def update_metainfo_releases(
    xml_text: str,
    version: str,
    release_date: str,
    update_slug: str | None = None,
) -> str:
    """Ensure `version` is the top <release> entry inside <releases>, preserving older entries."""
    pattern = re.compile(r"(<releases>\n)(.*?)(\n  </releases>)", re.DOTALL)
    match = pattern.search(xml_text)
    if not match:
        raise ValueError("Missing <releases> block in AppStream metainfo XML")

    existing_body = match.group(2)
    entry_re = re.compile(
        r'    <release version="([^"]+)" date="([^"]+)">\n'
        r'      <url type="details">([^<]+)</url>\n'
        r"    </release>"
    )
    entries = entry_re.findall(existing_body)
    if entries and entries[0][0] == version:
        return xml_text

    # Keep older releases, dropping any duplicate occurrence of `version`.
    kept = [
        f'    <release version="{v}" date="{d}">\n'
        f'      <url type="details">{u}</url>\n'
        f"    </release>"
        for v, d, u in entries
        if v != version
    ]
    slug = update_slug or version
    new_entry = (
        f'    <release version="{version}" date="{release_date}">\n'
        f'      <url type="details">https://nami-music.ru/updates/{slug}/</url>\n'
        f"    </release>"
    )
    new_body = "\n".join([new_entry, *kept])
    return xml_text[: match.start(2)] + new_body + xml_text[match.end(2) :]


def update_flatpak_manifest(
    yaml_text: str,
    tag: str,
    assets: Dict[str, Dict[str, str]],
) -> str:
    """Update x86_64 and aarch64 url/sha256 entries inside a Flatpak manifest YAML."""
    updated = yaml_text
    for nix_arch, fp_arch in (("x86_64-linux", "x86_64"), ("aarch64-linux", "aarch64")):
        asset = assets[nix_arch]
        new_url = f"{RELEASE_DL_ROOT}/{tag}/{asset['name']}"
        new_sha = asset["sha256"]
        block_re = re.compile(
            rf"(        only-arches:\n"
            rf"          - {re.escape(fp_arch)}\n"
            rf"        dest-filename: [^\n]+\n"
            rf"        url: )[^\n]+(\n"
            rf"        sha256: )[^\n]+",
        )
        updated, count = block_re.subn(rf"\g<1>{new_url}\g<2>{new_sha}", updated, count=1)
        if count != 1:
            raise ValueError(f"Could not update {fp_arch} source block in Flatpak manifest")
    return updated


def bash_array(name: str, items: List[str], quote: str = "'") -> str:
    if not items:
        return f"{name}=()"
    if len(items) == 1:
        return f"{name}=({quote}{items[0]}{quote})"
    inner = "\n".join(f"  {quote}{item}{quote}" for item in items)
    return f"{name}=(\n{inner}\n)"


def build_nami_bin(rel: Dict, metainfo_bytes: bytes) -> Tuple[Dict[str, bytes], str]:
    tag = rel["tag"]
    ver = rel["version"]
    pkgver = to_arch_pkgver(ver)
    pkgrel = 1
    pkgdesc = "Music player for your local library and self-hosted Nami server"
    depends = [
        "webkit2gtk-4.1",
        "gtk3",
        "libayatana-appindicator",
        "alsa-lib",
        "dbus",
        "hicolor-icon-theme",
    ]
    optdepends = [
        "ffmpeg: audio conversion and transcoding",
        "yt-dlp: network search and downloads",
        "pipewire-pulse: PipeWire audio output",
    ]
    x_name = rel["assets"]["x86_64-linux"]["name"]
    x_sha = rel["assets"]["x86_64-linux"]["sha256"]
    a_name = rel["assets"]["aarch64-linux"]["name"]
    a_sha = rel["assets"]["aarch64-linux"]["sha256"]
    meta_sha = sha256_bytes(metainfo_bytes)

    x_url_tpl = f"{RELEASE_DL_ROOT}/${{_tag}}/nami_${{_pkgver}}_amd64.deb"
    a_url_tpl = f"{RELEASE_DL_ROOT}/${{_tag}}/nami_${{_pkgver}}_arm64.deb"
    x_url = f"{RELEASE_DL_ROOT}/{tag}/{x_name}"
    a_url = f"{RELEASE_DL_ROOT}/{tag}/{a_name}"
    if x_name != f"nami_{ver}_amd64.deb":
        x_url_tpl = f"{RELEASE_DL_ROOT}/${{_tag}}/{x_name}"
    if a_name != f"nami_{ver}_arm64.deb":
        a_url_tpl = f"{RELEASE_DL_ROOT}/${{_tag}}/{a_name}"

    pkgbuild = "\n".join(
        [
            "# Maintainer: Nami <release@nami-music.ru>",
            "pkgname=nami-bin",
            f"_pkgver={ver}",
            f"pkgver={pkgver}",
            f"pkgrel={pkgrel}",
            f"_tag={tag}",
            f'pkgdesc="{pkgdesc}"',
            "arch=('x86_64' 'aarch64')",
            f'url="{SITE_URL}"',
            "license=('LicenseRef-proprietary')",
            bash_array("depends", depends),
            bash_array("optdepends", optdepends),
            "provides=('nami')",
            "conflicts=('nami')",
            "options=('!strip' '!debug')",
            "source=('ru.nami.desktop.metainfo.xml')",
            f"sha256sums=('{meta_sha}')",
            f"source_x86_64=(\"{x_url_tpl}\")",
            f"sha256sums_x86_64=('{x_sha}')",
            f"source_aarch64=(\"{a_url_tpl}\")",
            f"sha256sums_aarch64=('{a_sha}')",
            "",
            "package() {",
            '  tar -xf data.tar.* -C "$pkgdir"',
            '  rm -f "$pkgdir"/usr/share/keyrings/nami-archive*',
            '  install -Dm644 "$srcdir/ru.nami.desktop.metainfo.xml" "$pkgdir/usr/share/metainfo/ru.nami.desktop.metainfo.xml"',
            '  install -dm755 "$pkgdir/usr/share/nami"',
            '  printf "aur\\n" > "$pkgdir/usr/share/nami/aur-managed"',
            "}",
            "",
        ]
    )
    srcinfo = format_srcinfo(
        pkgname="nami-bin",
        pkgdesc=pkgdesc,
        pkgver=pkgver,
        pkgrel=pkgrel,
        url=SITE_URL,
        arch=["x86_64", "aarch64"],
        licenses=["LicenseRef-proprietary"],
        depends=depends,
        optdepends=optdepends,
        provides=["nami"],
        conflicts=["nami"],
        options=["!strip", "!debug"],
        source=["ru.nami.desktop.metainfo.xml"],
        sha256sums=[meta_sha],
        arch_sources={
            "x86_64": (x_url, x_sha),
            "aarch64": (a_url, a_sha),
        },
    )
    files = {
        "ru.nami.desktop.metainfo.xml": metainfo_bytes,
        "PKGBUILD": pkgbuild.encode("utf-8"),
        ".SRCINFO": srcinfo.encode("utf-8"),
    }
    return files, ver


def build_shiosai_bin(rel: Dict, metainfo_bytes: bytes) -> Tuple[Dict[str, bytes], str]:
    tag = rel["tag"]
    ver = rel["version"]
    pkgver = to_arch_pkgver(ver)
    pkgrel = 1
    pkgdesc = "GPU-accelerated desktop music player for Nami"
    depends = [
        "alsa-lib",
        "fontconfig",
        "freetype2",
        "libxkbcommon",
        "libxkbcommon-x11",
        "libxcb",
        "xcb-util-wm",
        "libxcursor",
        "vulkan-icd-loader",
        "wayland",
        "xdg-utils",
        "hicolor-icon-theme",
    ]
    optdepends = [
        "ffmpeg: audio conversion and transcoding",
        "xdg-desktop-portal: native file dialogs and global shortcuts",
        "pipewire-pulse: PipeWire audio output",
    ]
    x_name = rel["assets"]["x86_64-linux"]["name"]
    x_sha = rel["assets"]["x86_64-linux"]["sha256"]
    a_name = rel["assets"]["aarch64-linux"]["name"]
    a_sha = rel["assets"]["aarch64-linux"]["sha256"]
    meta_sha = sha256_bytes(metainfo_bytes)

    x_url_tpl = f"{RELEASE_DL_ROOT}/${{_tag}}/Shiosai-${{_pkgver}}-linux-x64.deb"
    a_url_tpl = f"{RELEASE_DL_ROOT}/${{_tag}}/Shiosai-${{_pkgver}}-linux-arm64.deb"
    x_url = f"{RELEASE_DL_ROOT}/{tag}/{x_name}"
    a_url = f"{RELEASE_DL_ROOT}/{tag}/{a_name}"
    if x_name != f"Shiosai-{ver}-linux-x64.deb":
        x_url_tpl = f"{RELEASE_DL_ROOT}/${{_tag}}/{x_name}"
    if a_name != f"Shiosai-{ver}-linux-arm64.deb":
        a_url_tpl = f"{RELEASE_DL_ROOT}/${{_tag}}/{a_name}"

    pkgbuild = "\n".join(
        [
            "# Maintainer: Nami <release@nami-music.ru>",
            "pkgname=shiosai-bin",
            f"_pkgver={ver}",
            f"pkgver={pkgver}",
            f"pkgrel={pkgrel}",
            f"_tag={tag}",
            f'pkgdesc="{pkgdesc}"',
            "arch=('x86_64' 'aarch64')",
            f'url="{SITE_URL}"',
            "license=('LicenseRef-proprietary')",
            bash_array("depends", depends),
            bash_array("optdepends", optdepends),
            "provides=('shiosai')",
            "conflicts=('shiosai')",
            "options=('!strip' '!debug')",
            "source=('ru.nami.shiosai.metainfo.xml')",
            f"sha256sums=('{meta_sha}')",
            f"source_x86_64=(\"{x_url_tpl}\")",
            f"sha256sums_x86_64=('{x_sha}')",
            f"source_aarch64=(\"{a_url_tpl}\")",
            f"sha256sums_aarch64=('{a_sha}')",
            "",
            "package() {",
            '  tar -xf data.tar.* -C "$pkgdir"',
            '  install -Dm644 "$srcdir/ru.nami.shiosai.metainfo.xml" "$pkgdir/usr/share/metainfo/ru.nami.shiosai.metainfo.xml"',
            '  install -dm755 "$pkgdir/usr/share/shiosai"',
            '  printf "aur\\n" > "$pkgdir/usr/share/shiosai/aur-managed"',
            "}",
            "",
        ]
    )
    srcinfo = format_srcinfo(
        pkgname="shiosai-bin",
        pkgdesc=pkgdesc,
        pkgver=pkgver,
        pkgrel=pkgrel,
        url=SITE_URL,
        arch=["x86_64", "aarch64"],
        licenses=["LicenseRef-proprietary"],
        depends=depends,
        optdepends=optdepends,
        provides=["shiosai"],
        conflicts=["shiosai"],
        options=["!strip", "!debug"],
        source=["ru.nami.shiosai.metainfo.xml"],
        sha256sums=[meta_sha],
        arch_sources={
            "x86_64": (x_url, x_sha),
            "aarch64": (a_url, a_sha),
        },
    )
    files = {
        "ru.nami.shiosai.metainfo.xml": metainfo_bytes,
        "PKGBUILD": pkgbuild.encode("utf-8"),
        ".SRCINFO": srcinfo.encode("utf-8"),
    }
    return files, ver


def build_nami_server_bin(rel: Dict, support_files: Dict[str, bytes]) -> Tuple[Dict[str, bytes], str]:
    tag = rel["tag"]
    ver = rel["version"]
    pkgver = to_arch_pkgver(ver)
    pkgrel = 1
    pkgdesc = "Self-hosted Nami music server"
    depends = ["gcc-libs", "glibc"]
    optdepends = [
        "ffmpeg: audio transcoding",
        "yt-dlp: network search and downloads",
        "libpulse: Discord Rich Presence bridge",
        "alsa-lib: Discord Rich Presence bridge",
        "libx11: Discord Rich Presence bridge",
    ]
    backup = ["etc/nami-server.env"]
    x_name = rel["assets"]["x86_64-linux"]["name"]
    x_sha = rel["assets"]["x86_64-linux"]["sha256"]
    a_name = rel["assets"]["aarch64-linux"]["name"]
    a_sha = rel["assets"]["aarch64-linux"]["sha256"]

    source_names = [
        "nami-server.service",
        "nami-server.sysusers",
        "nami-server.tmpfiles",
        "nami-server.env",
    ]
    source_shas = [sha256_bytes(support_files[n]) for n in source_names]

    # Prefix archive filenames with pkgver so shared $SRCDEST caches never collide.
    x_local = f"nami-server-linux-x86_64-{ver}.tar.gz"
    a_local = f"nami-server-linux-aarch64-{ver}.tar.gz"
    x_local_tpl = "nami-server-linux-x86_64-${_pkgver}.tar.gz"
    a_local_tpl = "nami-server-linux-aarch64-${_pkgver}.tar.gz"
    x_url_tpl = f"{x_local_tpl}::{RELEASE_DL_ROOT}/${{_tag}}/{x_name}"
    a_url_tpl = f"{a_local_tpl}::{RELEASE_DL_ROOT}/${{_tag}}/{a_name}"
    x_url = f"{x_local}::{RELEASE_DL_ROOT}/{tag}/{x_name}"
    a_url = f"{a_local}::{RELEASE_DL_ROOT}/{tag}/{a_name}"

    pkgbuild = "\n".join(
        [
            "# Maintainer: Nami <release@nami-music.ru>",
            "pkgname=nami-server-bin",
            f"_pkgver={ver}",
            f"pkgver={pkgver}",
            f"pkgrel={pkgrel}",
            f"_tag={tag}",
            f'pkgdesc="{pkgdesc}"',
            "arch=('x86_64' 'aarch64')",
            f'url="{SITE_URL}server/"',
            "license=('LicenseRef-proprietary')",
            bash_array("depends", depends),
            bash_array("optdepends", optdepends),
            "provides=('nami-server')",
            "conflicts=('nami-server')",
            "backup=('etc/nami-server.env')",
            "options=('!strip' '!debug')",
            bash_array("noextract", [x_local_tpl, a_local_tpl], quote='"'),
            bash_array("source", source_names),
            bash_array("sha256sums", source_shas),
            f'source_x86_64=("{x_url_tpl}")',
            f"sha256sums_x86_64=('{x_sha}')",
            f'source_aarch64=("{a_url_tpl}")',
            f"sha256sums_aarch64=('{a_sha}')",
            "",
            "package() {",
            '  local archive="nami-server-linux-${CARCH}-${_pkgver}.tar.gz"',
            '  install -dm755 "$pkgdir/usr/lib/nami-server" "$pkgdir/usr/bin"',
            '  tar -xzf "$srcdir/$archive" -C "$pkgdir/usr/lib/nami-server"',
            '  chmod 0755 "$pkgdir/usr/lib/nami-server/nami-server"',
            '  if [ -f "$pkgdir/usr/lib/nami-server/discord-bridge/nami-discord-bridge" ]; then',
            '    chmod 0755 "$pkgdir/usr/lib/nami-server/discord-bridge/nami-discord-bridge"',
            "  fi",
            '  ln -s /usr/lib/nami-server/nami-server "$pkgdir/usr/bin/nami-server"',
            '  install -Dm644 "$srcdir/nami-server.service" "$pkgdir/usr/lib/systemd/system/nami-server.service"',
            '  install -Dm644 "$srcdir/nami-server.sysusers" "$pkgdir/usr/lib/sysusers.d/nami-server.conf"',
            '  install -Dm644 "$srcdir/nami-server.tmpfiles" "$pkgdir/usr/lib/tmpfiles.d/nami-server.conf"',
            '  install -Dm644 "$srcdir/nami-server.env" "$pkgdir/etc/nami-server.env"',
            "}",
            "",
        ]
    )
    srcinfo = format_srcinfo(
        pkgname="nami-server-bin",
        pkgdesc=pkgdesc,
        pkgver=pkgver,
        pkgrel=pkgrel,
        url=f"{SITE_URL}server/",
        arch=["x86_64", "aarch64"],
        licenses=["LicenseRef-proprietary"],
        depends=depends,
        optdepends=optdepends,
        provides=["nami-server"],
        conflicts=["nami-server"],
        backup=backup,
        options=["!strip", "!debug"],
        noextract=[x_local, a_local],
        source=source_names,
        sha256sums=source_shas,
        arch_sources={
            "x86_64": (x_url, x_sha),
            "aarch64": (a_url, a_sha),
        },
    )
    files = {
        **support_files,
        "PKGBUILD": pkgbuild.encode("utf-8"),
        ".SRCINFO": srcinfo.encode("utf-8"),
    }
    return files, ver


def sync_all(root: Path, releases_path: Path, release_date: str, check_only: bool) -> List[Path]:
    releases = json.loads(read_lf_text(releases_path))
    linux_dir = root / "packaging" / "linux"
    flatpak_dir = root / "packaging" / "flatpak"
    aur_dir = root / "packaging" / "aur"

    planned: Dict[Path, bytes] = {}

    # 1. Update native AppStream metainfo <releases> and self-contained Flathub directories.
    for key, native_id, flathub_id in (
        ("nami", "ru.nami.desktop", "ru.nami_music.Nami"),
        ("shiosai", "ru.nami.shiosai", "ru.nami_music.Shiosai"),
    ):
        rel = releases[key]
        slug = update_url_slug(key, rel["version"])
        meta_path = linux_dir / f"{native_id}.metainfo.xml"
        meta_text = update_metainfo_releases(
            read_lf_text(meta_path), rel["version"], release_date, update_slug=slug
        )
        planned[meta_path] = meta_text.encode("utf-8")

        fp_dir = flatpak_dir / flathub_id
        fp_meta_path = fp_dir / f"{flathub_id}.metainfo.xml"
        fp_meta_text = update_metainfo_releases(
            read_lf_text(fp_meta_path), rel["version"], release_date, update_slug=slug
        )
        planned[fp_meta_path] = fp_meta_text.encode("utf-8")

        fp_path = fp_dir / f"{flathub_id}.yml"
        fp_text = update_flatpak_manifest(read_lf_text(fp_path), rel["tag"], rel["assets"])
        planned[fp_path] = fp_text.encode("utf-8")

    # 2. Generate self-contained AUR package directories.
    nami_files, _ = build_nami_bin(releases["nami"], planned[linux_dir / "ru.nami.desktop.metainfo.xml"])
    for name, data in nami_files.items():
        planned[aur_dir / "nami-bin" / name] = data

    shiosai_files, _ = build_shiosai_bin(releases["shiosai"], planned[linux_dir / "ru.nami.shiosai.metainfo.xml"])
    for name, data in shiosai_files.items():
        planned[aur_dir / "shiosai-bin" / name] = data

    server_support = {
        name: read_lf_bytes(linux_dir / name)
        for name in ("nami-server.service", "nami-server.sysusers", "nami-server.tmpfiles", "nami-server.env")
    }
    server_files, _ = build_nami_server_bin(releases["nami-server"], server_support)
    for name, data in server_files.items():
        planned[aur_dir / "nami-server-bin" / name] = data

    # 3. Compare or write with strict LF endings.
    changed: List[Path] = []
    for path, content in sorted(planned.items()):
        current = path.read_bytes() if path.exists() else None
        if current != content:
            changed.append(path)
            if not check_only:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(content)

    return changed


def main(argv: List[str] | None = None) -> int:
    default_root = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(description="Sync AUR, Flatpak, and AppStream metadata from releases.json")
    parser.add_argument("--root", type=Path, default=default_root, help="Repository root")
    parser.add_argument("--releases", type=Path, default=None, help="Path to releases.json")
    parser.add_argument(
        "--date",
        default=dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d"),
        help="Release date (YYYY-MM-DD) for new AppStream <release> entries",
    )
    parser.add_argument("--check", action="store_true", help="Exit non-zero if any generated file is out of date")
    args = parser.parse_args(argv)

    root = args.root.resolve()
    releases_path = (args.releases or (root / "packaging" / "nix" / "releases.json")).resolve()
    changed = sync_all(root, releases_path, args.date, check_only=args.check)

    if args.check:
        if changed:
            print("Linux packaging metadata is out of sync:", file=sys.stderr)
            for p in changed:
                print(f"  {p.relative_to(root).as_posix()}", file=sys.stderr)
            print("Run: python3 tools/sync-linux-packages.py", file=sys.stderr)
            return 1
        print("Linux packaging metadata is up to date.")
        return 0

    if changed:
        print(f"Updated {len(changed)} file(s):")
        for p in changed:
            print(f"  {p.relative_to(root).as_posix()}")
    else:
        print("No changes needed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
