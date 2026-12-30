{
  description = "Nami and Shiosai for Linux (official binary releases)";
  inputs.nixpkgs.url = "https://channels.nixos.org/nixos-26.05/nixexprs.tar.xz";

  outputs = { self, nixpkgs }:
    import ./packaging/nix/packages.nix {
      inherit nixpkgs;
      releasesPath = ./packaging/nix/releases.json;
    };
}
