# Nix

This repository exposes a Nix flake for the official Nami, Shiosai, and Nami Server Linux releases. Application source and the private repository are never inputs to this flake.

Run directly:

```bash
nix run github:MozzarellaCheesee/nami#nami
nix run github:MozzarellaCheesee/nami#shiosai
nix run github:MozzarellaCheesee/nami#nami-server
```

The subdirectory flake (`?dir=packaging/nix`) also remains supported:

```bash
nix run 'github:MozzarellaCheesee/nami?dir=packaging/nix#nami'
nix run 'github:MozzarellaCheesee/nami?dir=packaging/nix#shiosai'
nix run 'github:MozzarellaCheesee/nami?dir=packaging/nix#nami-server'
```

Wrappers set `NAMI_MANAGED_BY_NIX=1` (disabling in-app self-update) and expose fallback `ffmpeg` and `yt-dlp` (plus `xdg-utils` for desktop clients) on `PATH`.

`releases.json` is updated by the release workflows with pinned SHA-256 hashes, so Nix rejects modified release assets.
