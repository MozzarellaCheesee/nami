# Выпуск Nami, Shiosai и nami-server на Linux (AUR, Flatpak и остальные дистрибутивы)

Единый источник правды по версиям и SHA-256 — [`packaging/nix/releases.json`](nix/releases.json).
Скрипт [`tools/sync-linux-packages.py`](../tools/sync-linux-packages.py) синхронизирует из него все пакеты AUR, манифесты Flatpak и AppStream `<releases>`.

## Поддерживаемые форматы

| Система / дистрибутив | Формат | Пакеты / файлы |
|---|---|---|
| Debian / Ubuntu / Linux Mint / Pop!_OS | `.deb` + APT-репозиторий | `nami_*_amd64.deb`, `nami_*_arm64.deb`, `Shiosai-*-linux-{x64,arm64}.deb` |
| Fedora / RHEL / openSUSE | `.rpm` + DNF-репозиторий | `nami-*-1.{x86_64,aarch64}.rpm`, `Shiosai-*-linux-{x64,arm64}.rpm` |
| Arch / CachyOS / Manjaro / EndeavourOS | AUR (`PKGBUILD` + `.SRCINFO`) | `nami-bin`, `shiosai-bin`, `nami-server-bin` |
| Универсально (SteamOS, immutable, любые дистрибутивы) | Flatpak (Flathub / `.flatpak`) | `ru.nami_music.Nami`, `ru.nami_music.Shiosai` |
| Портативно на любом Linux | AppImage / `.tar.gz` | `Nami-*-linux-*.AppImage`, `Shiosai-*-linux-*.AppImage`, `nami-server-linux-*.tar.gz` |
| NixOS / Nix | Flake | `github:MozzarellaCheesee/nami#{nami,shiosai,nami-server}` |

## Структура

- `packaging/linux/` — общие `.desktop`, AppStream `*.metainfo.xml`, systemd unit (`nami-server.service`, `sysusers`, `tmpfiles`, `env`).
- `packaging/aur/{nami-bin,shiosai-bin,nami-server-bin}/` — полностью самодостаточные каталоги AUR (готовы к push в `aur.archlinux.org`).
- `packaging/flatpak/ru.nami_music.Nami/` и `packaging/flatpak/ru.nami_music.Shiosai/` — самодостаточные каталоги Flathub (`*.yml`, `*.desktop`, `*.metainfo.xml`, `flathub.json`), готовые к копированию в ветку PR `flathub/flathub`.
- `packaging/flatpak/` — шаблон `nami.flatpakrepo.in` и скрипт сборки `build-flatpak.sh`.
- `.github/workflows/linux-packages.yml` — проверка метаданных, сборка `.flatpak` (x86_64 и aarch64), проверка `.SRCINFO` в контейнере `archlinux:base-devel` и опциональная публикация в Releases и AUR.

## Разовая настройка

1. **Публичный репозиторий `MozzarellaCheesee/nami`:** скопировать `packaging/`, `tools/sync-linux-packages.py`, `tools/test-sync-linux-packages.py` и `.github/workflows/linux-packages.yml`. Все файлы проходят `public-content-guard.yml` (исходников приложений нет).
2. **AUR:**
   - Зарегистрировать аккаунт на `aur.archlinux.org` и добавить публичный SSH-ключ.
   - Положить приватный ключ в GitHub Actions Secret `AUR_SSH_PRIVATE_KEY` репозитория `MozzarellaCheesee/nami`.
   - Сделать первый push каждого пакета:
     ```bash
     git clone ssh://aur@aur.archlinux.org/nami-bin.git
     cp -a packaging/aur/nami-bin/. nami-bin/
     cd nami-bin && git add -A && git commit -m "initial import" && git push -u origin master
     ```
     Аналогично для `shiosai-bin` и `nami-server-bin`.
3. **Свой Flatpak-репозиторий (опционально):** использовать `packaging/flatpak/nami.flatpakrepo.in`, подставив base64 публичного GPG-ключа (`FLATPAK_GPG_KEY` или общий с `APT_GPG_KEY`).
4. **Flathub и верификация домена `nami-music.ru`:**
   - Сделать форк `https://github.com/flathub/flathub` (сняв галочку `Copy the master branch only`, чтобы скопировалась ветка `new-pr`).
   - Создать от `new-pr` две отдельные ветки (`add-nami` и `add-shiosai`), скопировать в корень каждой содержимое `packaging/flatpak/ru.nami_music.Nami/*` и `packaging/flatpak/ru.nami_music.Shiosai/*` соответственно.
   - Открыть два PR в `flathub/flathub` с базой **`new-pr`**, указав, что ты автор и разрешаешь распространение бинарников.
   - После создания репо на Flathub открыть `https://flathub.org/login` → Developer Portal → Verification → Website verification, получить UUID-токены и выложить их в `https://nami-music.ru/.well-known/org.flathub.VerifiedApps.txt` (каждый токен с новой строки, комментарии с `#`).

## Обычный выпуск

1. Обновить версии/SHA-256 в `packaging/nix/releases.json` (делают существующие `release.yml` / `shiosai.yml`).
2. Запустить:
   ```bash
   python3 tools/sync-linux-packages.py
   ```
3. Закоммитить обновлённые файлы и запустить workflow `Linux Packages (Flatpak & AUR)` (с `publish_flatpak: true` и/или `publish_aur: true`).

## Установка для пользователей

- **Arch / AUR:**
  ```bash
  yay -S nami-bin          # Nami Desktop (Tauri)
  yay -S shiosai-bin       # Shiosai (GPUI)
  yay -S nami-server-bin   # Сервер + systemd unit
  sudo systemctl enable --now nami-server
  ```
- **Flatpak (bundle):**
  ```bash
  flatpak install ./Nami-1.4.7-linux-x86_64.flatpak
  flatpak install ./Shiosai-0.0.4-beta-linux-x86_64.flatpak
  ```
