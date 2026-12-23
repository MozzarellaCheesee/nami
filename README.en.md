<p align="right">
  <a href="README.md">Русский</a> · <strong>English</strong>
</p>

<p align="center">
  <img src="assets/icon-wave.png" width="120" alt="Nami" />
</p>

<h1 align="center">Nami</h1>

<p align="center">
  <strong>your music, your day.</strong>
</p>

<p align="center">
  A local-first music player for Android, Windows and Linux, with an optional self-hosted server.<br/>
  Your files, on-demand streaming, karaoke lyrics, built-in <code>osu!</code> mode and plugins — no mandatory cloud.
</p>

<p align="center">
  <a href="https://github.com/MozzarellaCheesee/nami/releases/tag/v1.4.1-beta.5">
    <img src="https://img.shields.io/badge/release-1.4.1--beta.5-C24A34?style=for-the-badge" alt="Release 1.4.1-beta.5">
  </a>
  <a href="https://github.com/MozzarellaCheesee/nami/releases">
    <img src="https://img.shields.io/github/downloads/MozzarellaCheesee/nami/total?style=for-the-badge&label=Downloads&color=31343A" alt="Downloads">
  </a>
  <a href="https://github.com/MozzarellaCheesee/nami/issues">
    <img src="https://img.shields.io/github/issues/MozzarellaCheesee/nami?style=for-the-badge&color=31343A" alt="Issues">
  </a>
  <a href="https://github.com/MozzarellaCheesee/nami/stargazers">
    <img src="https://img.shields.io/github/stars/MozzarellaCheesee/nami?style=for-the-badge&color=2B5B84" alt="Stars">
  </a>
</p>

<p align="center">
  <a href="https://github.com/MozzarellaCheesee/nami/releases/latest"><strong>⬇ Download Nami</strong></a>
  &nbsp;·&nbsp;
  <a href="https://nami-music.ru"><strong>🌊 Website</strong></a>
  &nbsp;·&nbsp;
  <a href="https://nami-music.ru/plugins/"><strong>🧩 Plugin Docs</strong></a>
  &nbsp;·&nbsp;
  <a href="CHANGELOG.md"><strong>📋 Changelog</strong></a>
</p>

---

> [!IMPORTANT]
> Current beta: **`1.4.1-beta.5`**. The local library and self-hosted server are free and work without an account.

<table>
<tr>
<td width="33%" valign="top">

### 🎧 Android
- Native Kotlin + Jetpack Compose + Media3.
- Parametric EQ (speaker, Bluetooth, USB-C), USB bit-perfect (**beta**).
- Synced lyrics, furigana, romaji, karaoke.
- Auto playlist covers, widgets and Nami Link remote.

</td>
<td width="34%" valign="top">

### 🖥️ Windows & Linux
- Tauri 2 + React + native Rust audio engine.
- WASAPI exclusive, ASIO, ALSA `hw:` (**beta**), DSD/DoP.
- Air floating UI, AMOLED theme, themes and plugins.
- Drag & Drop, folder watching, mini player.

</td>
<td width="33%" valign="top">

### 🦀 Nami Server
- Rust + Axum + SQLite + Docker.
- Byte-for-byte Range streaming, Opus/AAC transcoding, HLS.
- Durable multi-device sync.
- Multi-user libraries, Jam sessions and OpenSubsonic.

</td>
</tr>
</table>

## Features

| Area | Highlights |
|---|---|
| **Audio & DSP** | Parametric EQ, AutoEQ preset import, Sound Moods (`Slowed + Reverb`, `Speed Up`, `Bass Boost`, `8D`, `Lo-Fi`), Freesound ambient layers, BPM/key detection, A–B loops, gapless and crossfade. |
| **Local library** | Works fully without a server. Drag & Drop, smart deduplication, moved/renamed file detection, automatic folder watching, smart playlists and backups. |
| **Search & import** | Stream and download from YouTube, SoundCloud and Deezer; import playlists (Spotify, Yandex Music, SoundCloud, YouTube, Deezer, Exportify CSV); Deezer charts with original ordering. |
| **Sync & Nami Link** | Persistent offline queue, reliable delivery without losing edits, separate caches per server and user, playback handoff and two-way audio effects sync in remote mode. |
| **`osu!` mode & OWC** | Supports `osu!stable` and `osu!lazer`, beatmap browser, `NM / HT / DT / NC`, video & storyboard previews, Skillset Analyzer in profiles, OWC mappools (`2013–2026`), VODs and `osu!live`. |
| **Plugins v1** | Sandboxed plugins with permissions, built-in plugins (AutoEQ, OBS Now Playing, Pomodoro, LRCLIB Plus, `osu!` Autopause), Midnight Sakura and Cyber AMOLED themes. Docs: [nami-music.ru/plugins](https://nami-music.ru/plugins/). |
| **Lyrics & languages** | Synced LRC lyrics, Japanese furigana & romaji, translation (DeepL / ML Kit), word-by-word karaoke (**beta**). Localized into **16 languages**. |

## Installation

### Apps
- **Windows:** NSIS / MSI (`x64`, `ARM64`) — [latest release](https://github.com/MozzarellaCheesee/nami/releases/latest).
- **Linux:** `AppImage`, `DEB`, `RPM` (`x86_64`, `ARM64`) — [latest release](https://github.com/MozzarellaCheesee/nami/releases/latest).
- **Android 8.0+:** APK — [latest release](https://github.com/MozzarellaCheesee/nami/releases/latest).

### Nami Server

**Linux / macOS:**
```bash
curl -fsSL https://raw.githubusercontent.com/MozzarellaCheesee/nami/main/install.sh | bash
```

**Windows (PowerShell):**
```powershell
irm https://raw.githubusercontent.com/MozzarellaCheesee/nami/main/install.ps1 | iex
```

---

<p align="center">
  Found a bug or have an idea? <a href="https://github.com/MozzarellaCheesee/nami/issues">Open an issue</a> · Full release history in <a href="CHANGELOG.md">CHANGELOG.md</a>.
</p>