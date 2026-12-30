# Nix

This repository exposes a Nix flake for the official Nami and Shiosai Linux `.deb` releases. Application source and the private repository are never inputs to this flake.

Run either client directly:

```bash
nix run github:MozzarellaCheesee/nami#nami
nix run github:MozzarellaCheesee/nami#shiosai
```

The subdirectory flake (`?dir=packaging/nix`) also remains supported:

```bash
nix run 'github:MozzarellaCheesee/nami?dir=packaging/nix#nami'
nix run 'github:MozzarellaCheesee/nami?dir=packaging/nix#shiosai'
```

Both wrappers set `NAMI_MANAGED_BY_NIX=1` (disabling in-app self-update) and expose `xdg-utils`, `ffmpeg`, and `yt-dlp` on `PATH` as fallbacks.

`releases.json` is updated by the release workflows with pinned SHA-256 hashes, so Nix rejects modified release assets. `nami-server` is not packaged in this flake (desktop clients only).
