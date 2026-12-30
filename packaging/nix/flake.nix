{
  description = "Nami and Shiosai for Linux (official binary releases)";
  inputs.nixpkgs.url = "https://channels.nixos.org/nixos-26.05/nixexprs.tar.xz";

  outputs = { self, nixpkgs }:
    let
      releases = builtins.fromJSON (builtins.readFile ./releases.json);
      systems = [ "x86_64-linux" "aarch64-linux" ];
    in {
      packages = nixpkgs.lib.genAttrs systems (system:
        let
          pkgs = nixpkgs.legacyPackages.${system};
          inherit (pkgs) lib;
          package = pname: release:
            let
              tauri = pname == "nami";
              binary = if tauri then "nami-desktop" else "shiosai";
              asset = release.assets.${system};
              runtime = with pkgs; [
                wayland libxkbcommon libX11 libxcb xorg.xcbutilwm libXcursor libXrandr
                libglvnd vulkan-loader libpulseaudio libappindicator-gtk3
              ];
            in pkgs.stdenv.mkDerivation {
              inherit pname;
              version = release.version;
              src = pkgs.fetchurl {
                url = "https://github.com/MozzarellaCheesee/nami/releases/download/${release.tag}/${asset.name}";
                inherit (asset) sha256;
              };
              nativeBuildInputs = with pkgs; [ dpkg autoPatchelfHook wrapGAppsHook3 ];
              buildInputs = with pkgs; [
                stdenv.cc.cc.lib alsa-lib dbus gtk3 glib gdk-pixbuf cairo
                fontconfig freetype xdotool
              ] ++ runtime ++ lib.optionals tauri [ webkitgtk_4_1 libsoup_3 ];
              dontUnpack = true;
              installPhase = ''
                runHook preInstall
                dpkg-deb -x "$src" unpacked
                mkdir -p "$out"
                cp -r unpacked/usr/. "$out/"
                test -x "$out/bin/${binary}"
                for desktop in "$out"/share/applications/*.desktop; do
                  sed -i -E "s@^Exec=(/usr/bin/)?${binary}( |$)@Exec=$out/bin/${binary}\\2@" "$desktop"
                done
                runHook postInstall
              '';
              preFixup = ''
                gappsWrapperArgs+=(
                  --set NAMI_MANAGED_BY_NIX 1
                  --prefix PATH : "${lib.makeBinPath [ pkgs.xdg-utils ]}"
                  --suffix LD_LIBRARY_PATH : "${lib.makeLibraryPath runtime}"
                )
              '';
              meta = {
                mainProgram = binary;
                platforms = systems;
                homepage = "https://nami-music.ru/";
              };
            };
          clients = lib.mapAttrs package releases;
        in clients // { default = clients.nami or clients.shiosai; });
    };
}
