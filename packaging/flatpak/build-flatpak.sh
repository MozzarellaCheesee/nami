#!/usr/bin/env bash
# Builds a Flatpak single-file bundle (and optionally populates an OSTree repo).
#   build-flatpak.sh <nami|shiosai> <out-dir> [--repo <ostree-repo>] [--gpg-key <key-id>]
set -euo pipefail

if [ "$#" -lt 2 ]; then
  echo "Usage: $0 <nami|shiosai> <out-dir> [--repo <ostree-repo>] [--gpg-key <key-id>]" >&2
  exit 1
fi

target="$1"
out_dir="$2"
shift 2

repo=""
gpg_key=""
while [ "$#" -gt 0 ]; do
  case "$1" in
    --repo)
      repo="${2:-}"
      shift 2
      ;;
    --gpg-key)
      gpg_key="${2:-}"
      shift 2
      ;;
    *)
      echo "Unknown option: $1" >&2
      exit 1
      ;;
  esac
done

script_dir="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"
repo_root="$(CDPATH= cd -- "$script_dir/../.." && pwd)"
releases_json="$repo_root/packaging/nix/releases.json"

case "$target" in
  nami)
    app_id="ru.nami_music.Nami"
    binary="nami-desktop"
    display="Nami"
    ;;
  shiosai)
    app_id="ru.nami_music.Shiosai"
    binary="shiosai"
    display="Shiosai"
    ;;
  *)
    echo "Unsupported target: $target (expected nami or shiosai)" >&2
    exit 1
    ;;
esac

app_dir="$script_dir/$app_id"
manifest="$app_dir/$app_id.yml"
desktop_file="$app_dir/$app_id.desktop"
metainfo_file="$app_dir/$app_id.metainfo.xml"

version="$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))[sys.argv[2]]["version"])' "$releases_json" "$target")"
arch="$(uname -m)"
case "$arch" in
  x86_64|aarch64) ;;
  arm64) arch="aarch64" ;;
  *)
    echo "Unsupported host architecture: $arch" >&2
    exit 1
    ;;
esac

if command -v desktop-file-validate >/dev/null 2>&1; then
  desktop-file-validate "$desktop_file"
fi
if command -v appstreamcli >/dev/null 2>&1; then
  appstreamcli validate --no-net "$metainfo_file"
fi
if command -v flatpak >/dev/null 2>&1 && flatpak info org.flatpak.Builder >/dev/null 2>&1; then
  (cd "$app_dir" && flatpak run --command=flatpak-builder-lint org.flatpak.Builder manifest "$app_id.yml")
  (cd "$app_dir" && flatpak run --command=flatpak-builder-lint org.flatpak.Builder appstream "$app_id.metainfo.xml")
fi

work_dir="$(mktemp -d "${TMPDIR:-/tmp}/flatpak-${target}-XXXXXX")"
cleanup() {
  rm -rf "$work_dir"
}
trap cleanup EXIT

build_dir="$work_dir/build"
if [ -z "$repo" ]; then
  repo="$work_dir/repo"
fi

mkdir -p "$out_dir" "$repo"

builder_args=(
  --force-clean
  "--repo=$repo"
  "--arch=$arch"
)
if [ -n "$gpg_key" ]; then
  builder_args+=("--gpg-sign=$gpg_key")
fi

(cd "$app_dir" && flatpak-builder "${builder_args[@]}" "$build_dir" "$app_id.yml")

# Verify there are no unresolved shared libraries inside the Flatpak runtime.
ldd_out="$(cd "$app_dir" && flatpak-builder --run "$build_dir" "$app_id.yml" ldd "/app/bin/$binary" 2>&1 || true)"
printf '%s\n' "$ldd_out"
if printf '%s\n' "$ldd_out" | grep -q 'not found'; then
  echo "Missing shared libraries in /app/bin/$binary inside Flatpak runtime" >&2
  exit 1
fi

bundle_name="${display}-${version}-linux-${arch}.flatpak"
bundle_args=(--arch="$arch")
if [ -n "$gpg_key" ]; then
  bundle_args+=(--gpg-keys="$gpg_key")
fi
flatpak build-bundle "${bundle_args[@]}" "$repo" "$out_dir/$bundle_name" "$app_id"
test -s "$out_dir/$bundle_name"
echo "Built $out_dir/$bundle_name"
