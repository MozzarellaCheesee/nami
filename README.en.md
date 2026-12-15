[Русский](README.md) · **English**

<p align="center">
  <img src="assets/icon-wave.png" width="120" alt="Nami" />
</p>

<h1 align="center">Nami</h1>

<p align="center">
  <strong>your music, your day.</strong>
</p>

<p align="center">
  A personal music player for people who keep their own collection.<br/>
  Play FLAC and Hi-Res audio, follow synced lyrics, and see what you've been listening to. Run your own server if you want to sync devices.
</p>

<p align="center">
  <a href="https://github.com/MozzarellaCheesee/nami/releases/latest">
    <img src="https://img.shields.io/github/v/release/MozzarellaCheesee/nami?display_name=tag&style=for-the-badge&label=Latest%20release&color=C24A34" alt="Latest release">
  </a>
  <a href="https://github.com/MozzarellaCheesee/nami/releases">
    <img src="https://img.shields.io/github/downloads/MozzarellaCheesee/nami/total?style=for-the-badge&label=Downloads&color=31343A" alt="Downloads">
  </a>
  <a href="https://github.com/MozzarellaCheesee/nami/issues">
    <img src="https://img.shields.io/github/issues/MozzarellaCheesee/nami?style=for-the-badge&color=31343A" alt="Issues">
  </a>
</p>

<p align="center">
  <a href="https://github.com/MozzarellaCheesee/nami/releases/latest"><strong>⬇ Download Nami</strong></a>
  &nbsp; · &nbsp;
  <a href="https://nami-music.ru"><strong>🌊 Project website</strong></a>
  &nbsp; · &nbsp;
  <a href="#nami-server"><strong>🖥 Nami Server</strong></a>
</p>

---

> [!NOTE]
> **Nami is closed source.** This repository hosts public app and server releases, installers, and documentation. The source code is in a private repository.

## 📸 Nami in action

<p align="center">
  <img src="https://nami-music.ru/img/home.d83cb52e.webp" width="31%" alt="Nami home screen" />
  <img src="https://nami-music.ru/img/library.f3c07be6.webp" width="31%" alt="Nami library" />
  <img src="https://nami-music.ru/img/player.60dba2a7.webp" width="31%" alt="Nami player" />
  <img src="https://nami-music.ru/img/recap1.ac363360.webp" width="31%" alt="Nami listening recap" />
</p>

## 🎧 What is Nami?

Nami organizes the music files you already have. You can build playlists, follow lyrics, and keep a record of what you play.

To get started, install the APK and choose your music folders. If you want the same library on several devices, set up **Nami Server** for streaming and sync.

---

## ✨ Why Nami?

| | |
|---|---|
| 🎼 **Your own collection** | Play your files without a subscription. |
| 🔊 **Audio controls** | Play FLAC and Hi-Res files, adjust the EQ, and inspect the audio path. |
| 🎤 **Lyrics in the player** | Follow synced lines or word-by-word karaoke (beta), with furigana and romaji for Japanese songs. |
| 📴 **Local playback** | Listen without a server or a permanent internet connection. |
| 🖥 **Phone and computer** | Use the same library on Android, Windows, and Linux through Nami Server. |
| 🌐 **Self-hosting** | Upload and stream music, sync devices, and create multiple user accounts on your own server. |
| 📊 **Listening history** | See what you play most and revisit it in your listening recaps. |

---

# 🚀 Download and get started

### Android

Download the latest APK from GitHub Releases.

<p align="center">
  <a href="https://github.com/MozzarellaCheesee/nami/releases/latest">
    <img src="https://img.shields.io/badge/Download%20Android%20APK-C24A34?style=for-the-badge&logo=android&logoColor=white" alt="Download Android APK">
  </a>
</p>

**Requires Android 8.0 or later.**

1. Open Nami.
2. Grant access to your music.
3. Choose your music folders.
4. Start listening.

Install updates from **Settings → Updates** in the app.

> [!TIP]
> You can play local files without setting up Nami Server.

---

# 🎛 What Nami can do

## 🎼 Formats

Supported formats vary by platform and device. They include:

`FLAC` · `ALAC` · `DSD` · `DSF` · `DFF` · `WavPack` · `APE` · `TAK` · `WAV` · `AIFF` · `Musepack` · `Opus` · `AAC` · `MP3` · `Ogg Vorbis` · `MOD` · `XM` · `IT` · `S3M` · `NSF` · `SPC` · `VGM` · `CUE`

## 🎵 Player

- FLAC, ALAC, DSD/DSF/DFF, and other audio formats
- Hi-Res playback
- USB bit-perfect on Android (beta) uses the Android 14+ preferred mixer attributes API through AudioTrack. It requires a USB DAC, firmware that exposes `BIT_PERFECT`, and a supported output format.
- Graphic and 10–24 band parametric EQ (filter type, Q, preamp) and AutoEq
- One-tap audio effects (`Slowed + Reverb`, `Nightcore`, `Lo-Fi`, `Bass Boost`, `8D`)
- ReplayGain for volume leveling (beta)
- Crossfade, limiter, crossfeed (beta), and Hi-Fi bypass (beta)
- Nami Link remote playback control between phone and desktop/DAP over Bluetooth or LAN
- Whole-library or selective track conversion to Ogg Opus (skipping already-converted files)
- Waveform, BPM, and musical key in the player
- Queue controls
- Playback speed and Learn mode
- Gapless playback on compatible transitions
- Background playback and system media controls

Audio output options depend on your device.

---

## 📚 Library

Browse albums, artists, tracks, and folders, or search the collection. Build playlists and rule-based smart playlists, mark favorites, and rate tracks. Nami keeps listening history and statistics, and offers offline access.

Android can export a library backup. Desktop can export and import backups.

Import playlists from links, plain-text tracklists, Spotify links (beta), or Exportify CSVs; Nami matches tracks against your library. Share lyric quote cards from the player, and unlock collectible 3D listener badges in stats.

## 🔌 Integrations and sharing

- Browse tracks, albums, favorites, and playlists in Android Auto (beta).
- Cast from Android to Chromecast and DLNA/UPnP receivers on your local network.
- Discord Rich Presence works directly on desktop without a server or through the Nami Server bridge.
- Scrobble to Last.fm with a session key or to ListenBrainz with a user token.
- Share music on your local network with Wi-Fi Drop.

---

## 🎤 Lyrics and karaoke

Nami shows line-synced lyrics and supports word-by-word karaoke (beta). The Windows app or Nami Server separates vocals with HT-Demucs and aligns the words with MMS. Android requests the timings from Nami Server and displays them in the player.

For Japanese songs, you can follow the lyrics line by line with furigana, romaji, and a translation.

In study mode (beta) on Android, tap a word to look it up and export your vocabulary to Anki (`.apkg`).

---

## 🧠 Learn mode

Slow a track down without changing its pitch, repeat a passage with a precise A–B loop, or add pauses and gradually increase the tempo. You can also save notes and set the tempo and key for the material you're practicing.

---

## 📊 Listening stats and recaps

Nami keeps a listening history. Depending on how you use the app, you can see listening time, track ratings, top artists and tracks, listening breakdowns, and monthly and yearly recaps. My Wave recommends tracks from your own library.

---

# 🖥 Nami on desktop

| Platform | Builds |
|---|---|
| **Windows** | x64, ARM64 |
| **Linux** | x86_64, ARM64 (AppImage, `.deb`, `.rpm`) |
| **macOS (beta)** | Unsigned universal DMG test build for Apple Silicon and Intel, available as a CI artifact. |

Find Windows and Linux builds in [GitHub Releases](https://github.com/MozzarellaCheesee/nami/releases).

The desktop app can play local folders, run an integrated local server wizard, or connect to Nami Server. It supports automatic app updates, playlists, favorites, history, device sync, parametric EQ and one-tap sound effects, synced lyrics, lyric quote cards, and right-click "Open in folder". Word-by-word karaoke is in beta on Windows. You can hand off playback through Nami Server, control playback on another device, and send music to compatible devices.

On Linux, direct ALSA output (beta) is available if an ALSA `hw:` device appears in the output list.

---

<a id="nami-server"></a>

# 🌐 Nami Server

Host your music library at home, on a NAS, or on a VPS with Nami Server.

```text
                     ┌───────────────┐
                     │  Nami Server  │
                     │   Your data   │
                     └───────┬───────┘
                             │
              ┌──────────────┼──────────────┐
              │              │              │
          📱 Android      💻 Windows     🐧 Linux
              │              │              │
              └──────────────┼──────────────┘
                             │
                      🎵 Your library
```

### What does the server do?

- Shares a library across devices and streams music to them
- Syncs playlists, favorites, listening history, and ratings
- Accepts music uploads and lets clients download tracks for offline listening
- Supports multiple users, Jam sessions for listening together, and share links
- Supports Discord Rich Presence with a linked account and compatible setup
- Provides a web interface and a Docker deployment option

Follow artists in New Releases and opt in to Android notifications. Nami Server checks Deezer for new releases.

OpenSubsonic support (beta, partial) lets third-party clients connect with a separate Subsonic password. You can browse and search the library, stream and download tracks, and read playlists. Playlist editing through OpenSubsonic is unavailable.

### Install the server

**Linux**

```bash
curl -fsSL https://raw.githubusercontent.com/MozzarellaCheesee/nami/main/install.sh | bash
```

**Windows PowerShell (run as administrator)**

```powershell
irm https://raw.githubusercontent.com/MozzarellaCheesee/nami/main/install.ps1 | iex
```

**Docker**

```bash
docker run -d \
  --name nami \
  --restart unless-stopped \
  -p 4533:4533 \
  -v /path/to/music:/music:ro \
  -v nami-data:/data \
  ghcr.io/mozzarellacheesee/nami-server:latest
```

Once the server is running, open its web interface and connect your device in Nami under **Settings → Server**.

> [!IMPORTANT]
> Set up HTTPS and decide how you'll manage remote access before exposing the server to the internet. For home use, you can keep the server on your local network.

---

# 🔄 One account across devices

```text
        📱 Phone
             │
             │
             ▼
     ┌───────────────┐
     │  Nami Server  │
     └───────────────┘
             ▲
             │
             │
        💻 Computer
```

Hand off playback from your phone to your computer through Nami Server. Ratings and playlists sync across devices. Tracks you've downloaded for offline listening are available when you can't reach the server.

---

# 🎨 Make Nami your own

On desktop and Android, switch between the Classic and Air visual styles, pick a theme, set your own colors and fonts, or take an accent color from the album cover. Desktop also supports AMOLED mode, Now Playing layouts, and keyboard shortcuts.

Android has home-screen widgets and Quick Settings tiles for play/pause and the sleep timer.

---

# Coming from…

**Poweramp.** Point Nami at the same music folders. On Android, import your exported M3U8 playlists. Set up EQ and audio output again in Nami.

**Symfonium + Navidrome.** If you move your music to Nami Server, you can keep Symfonium as your client. Check whether the OpenSubsonic features you use are supported. Nami's own apps connect to Nami Server. If you keep Navidrome, continue using your existing client for it.

**Plexamp.** Point Nami at the music files you used with Plex. Set up Nami Server if you want streaming and device sync. Your Plex account, library, and listening history stay in Plex.

**Spotify.** Paste a playlist link on Android (beta) or an Exportify CSV on desktop. Nami rebuilds the playlist from tracks in your library. Streaming and subscription downloads stay in Spotify.

---

# 🔐 Privacy and control

Local playback works without a Nami account, a server, or a permanent internet connection.

If you use Nami Server, your collection stays on the server you choose. You control access and enable external services separately. You can keep the server on your home network or set up remote access through your own HTTPS reverse proxy, Tailscale, or another method that suits your setup.

---

# 🗺 Roadmap

### Already available

- ✅ Android, Windows, and Linux apps
- ✅ Nami Server, library sync, playlists, and history
- ✅ Graphic and 10–24 band parametric EQ, AutoEq, and one-tap audio effects
- ✅ Selectable Classic and Air visual styles, collectible 3D badges, and lyric quote cards
- ✅ Jam, Nami Link, and flexible Discord Rich Presence (direct or via server)
- ✅ Universal playlist import (links, plain text, Exportify CSV) and selective Opus converter
- ✅ Synced lyrics and word-by-word karaoke (beta)
- ✅ Furigana and romaji
- ✅ Listening stats, recaps, smart playlists, and offline downloads
- ✅ Android USB bit-perfect, ReplayGain, crossfeed, Hi-Fi bypass, and Linux ALSA `hw:` output (beta)
- ✅ Study mode (beta) with Anki vocabulary export
- ✅ macOS test build (beta)
- ✅ Android Auto (beta), Chromecast, and DLNA/UPnP
- ✅ Last.fm and ListenBrainz scrobbling
- ✅ OpenSubsonic (beta, partial support)
- ✅ Spotify playlist import by link (beta) and via Exportify CSV
- ✅ New-release notifications, Wi-Fi Drop, and backups
- ✅ Android home-screen widgets and Quick Settings tiles

### In development

- 🔄 Further work on the audio path
- 🔄 More language and practice features
- 🔄 More library tools
- 🔄 Continued desktop development
- 🔄 More self-hosting options
- 🔄 More ways to customize the interface

> [!NOTE]
> Availability varies by platform and release. See [CHANGELOG.md](CHANGELOG.md) for the latest changes.

---

# 📦 Where to find things

| Section | What you'll find |
|---|---|
| **[Releases](https://github.com/MozzarellaCheesee/nami/releases)** | Android APK, desktop builds, and server releases |
| **[CHANGELOG](CHANGELOG.md)** | Release notes |
| **[Website](https://nami-music.ru)** | Project site, downloads, and instructions |
| **[Issues](https://github.com/MozzarellaCheesee/nami/issues)** | Bugs, suggestions, and ideas |
| **[`recaps/`](recaps/)** | Designs for monthly and yearly listening recaps |
| **Server installer** | `install.sh` / `install.ps1` |
| **Docker** | `ghcr.io/mozzarellacheesee/nami-server:latest` |

---

# ❓ FAQ

<details>
<summary><strong>Do I need Nami Server?</strong></summary>

For local playback, install Nami on Android or desktop and select your music folders.

Use Nami Server for a shared library across devices, remote access, sync, or Jam.
</details>

<details>
<summary><strong>Do I need internet access to listen?</strong></summary>

You can play local files offline. Features that connect to a server or external service need network access.
</details>

<details>
<summary><strong>Is this a streaming service?</strong></summary>

Nami plays music from your own collection. With Nami Server, you can stream that collection to your devices.
</details>

<details>
<summary><strong>Where is the source code?</strong></summary>

The source is in a private repository. This repository hosts public releases, installers, documentation, and release notes.
</details>

<details>
<summary><strong>How do I update Nami?</strong></summary>

On Android, check **Settings → Updates**. For desktop and server updates, use GitHub Releases.
</details>

---

# 🐛 Found a problem?

Open an [issue](https://github.com/MozzarellaCheesee/nami/issues) with your Nami version, platform, and device. Describe what happened and how to reproduce it. Include a screenshot or log if it helps explain the problem.

---

# ❤️ Support Nami

Nami is an independent project. Try the app, star the repository, or donate directly to the developer.

<p align="center">
  <a href="https://github.com/MozzarellaCheesee/nami/releases/latest">
    <img src="https://img.shields.io/badge/⬇%20Try%20Nami-C24A34?style=for-the-badge" alt="Try Nami">
  </a>
  <a href="https://github.com/MozzarellaCheesee/nami/stargazers">
    <img src="https://img.shields.io/badge/⭐%20Star%20on%20GitHub-31343A?style=for-the-badge&logo=github" alt="Star Nami">
  </a>
</p>

<p align="center">
  <a href="https://www.donationalerts.com/r/mozzarellacheese">
    <img src="https://img.shields.io/badge/Support%20the%20developer-31343A?style=for-the-badge" alt="Support Nami">
  </a>
</p>

---

<p align="center">
  <img src="assets/icon-wave.png" width="64" alt="Nami">
</p>

<h3 align="center">Nami — your music, your day.</h3>

<p align="center">
  <a href="https://nami-music.ru">nami-music.ru</a>
  &nbsp;·&nbsp;
  <a href="https://github.com/MozzarellaCheesee/nami/releases/latest">Download</a>
  &nbsp;·&nbsp;
  <a href="https://github.com/MozzarellaCheesee/nami/issues">Issues</a>
</p>
