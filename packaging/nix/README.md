# Nix

This directory contains a small Nix flake for the official Linux packages.

It downloads only `.deb` files from the public GitHub Releases repository. The application source and the private repository are never inputs to this flake.

Run either application directly:

    nix run .#nami
    nix run .#shiosai

For a public checkout use:

    nix run github:MozzarellaCheesee/nami#nami
    nix run github:MozzarellaCheesee/nami#shiosai

`releases.json` is updated by the public release workflows after a release is uploaded. Its SHA-256 values are pinned so Nix refuses a changed asset.
