{ nixpkgs, releasesPath }:
let
  releases = builtins.fromJSON (builtins.readFile releasesPath);
  systems = [ "x86_64-linux" "aarch64-linux" ];
in {
  packages = nixpkgs.lib.genAttrs systems (system:
    let
      pkgs = nixpkgs.legacyPackages.${system};
      inherit (pkgs) lib;
      clientPackage = pname: release:
        let
          tauri = pname == "nami";
          binary = if tauri then "nami-desktop" else "shiosai";
          asset = release.assets.${system};
          runtime = with pkgs; [
            wayland libxkbcommon libX11 libxcb xorg.xcbutilwm libXcursor libXrandr
            libglvnd vulkan-loader libpulseaudio libappindicator-gtk3
          ];
          extraTools = with pkgs; [ xdg-utils ffmpeg yt-dlp ];
        in pkgs.stdenv.mkDerivation {
          inherit pname;
          version = release.version;
          src = pkgs.fetchurl {
            url = "https://github.com/MozzarellaCheesee/nami/releases/download/${release.tag}/${asset.name}";
            inherit (asset) sha256;
          };
          nativeBuildInputs = with pkgs; [ dpkg autoPatchelfHook wrapGAppsHook3 ];
          buildInputs = with pkgs; [
            stdenv.cc.cc.lib alsa-lib dbus gtk3 glib gdk-pixbuf cairo librsvg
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
              --suffix PATH : "${lib.makeBinPath extraTools}"
              --suffix LD_LIBRARY_PATH : "${lib.makeLibraryPath runtime}"
            )
          '';
          meta = {
            mainProgram = binary;
            platforms = systems;
            homepage = "https://nami-music.ru/";
          };
        };
      serverPackage = release:
        let
          asset = release.assets.${system};
          extraTools = with pkgs; [ ffmpeg yt-dlp ];
        in pkgs.stdenv.mkDerivation {
          pname = "nami-server";
          version = release.version;
          src = pkgs.fetchurl {
            url = "https://github.com/MozzarellaCheesee/nami/releases/download/${release.tag}/${asset.name}";
            inherit (asset) sha256;
          };
          nativeBuildInputs = with pkgs; [ autoPatchelfHook makeWrapper ];
          buildInputs = with pkgs; [ stdenv.cc.cc.lib ]
            ++ lib.optionals (system == "x86_64-linux") [ libpulseaudio alsa-lib libX11 ];
          dontUnpack = true;
          installPhase = ''
            runHook preInstall
            mkdir -p "$out/libexec/nami-server" "$out/bin"
            tar -xzf "$src" -C "$out/libexec/nami-server"
            chmod 0755 "$out/libexec/nami-server/nami-server"
            if [ -f "$out/libexec/nami-server/discord-bridge/nami-discord-bridge" ]; then
              chmod 0755 "$out/libexec/nami-server/discord-bridge/nami-discord-bridge"
            fi
            makeWrapper "$out/libexec/nami-server/nami-server" "$out/bin/nami-server" \
              --set NAMI_MANAGED_BY_NIX 1 \
              --suffix PATH : "${lib.makeBinPath extraTools}"
            runHook postInstall
          '';
          preFixup = ''
            if [ -d "$out/libexec/nami-server/discord-bridge" ]; then
              addAutoPatchelfSearchPath "$out/libexec/nami-server/discord-bridge"
            fi
          '';
          meta = {
            mainProgram = "nami-server";
            platforms = systems;
            homepage = "https://nami-music.ru/";
          };
        };
      built = lib.mapAttrs (pname: release:
        if pname == "nami-server" then serverPackage release else clientPackage pname release
      ) releases;
    in built // { default = built.nami or built.shiosai or built.nami-server; });
}
