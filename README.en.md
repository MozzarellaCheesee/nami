<div align="right">
  <a href="README.md">Русский</a> · <strong>English</strong>
</div>

<div align="center">

<br/>

<img src="assets/icon-wave.png" width="128" alt="Nami" />

# Nami

### **your music, your day.**

A local-first music player for **Android**, **Windows** and **Linux**, with an optional self-hosted **Rust** server.<br/>
FLAC & Hi-Res · synced karaoke lyrics · parametric EQ · built-in <code>osu!</code> mode · plugins — **no mandatory cloud**.

<br/>

<a href="https://github.com/MozzarellaCheesee/nami/releases/tag/v1.4.5"><img src="https://img.shields.io/badge/release-1.4.5-C24A34?style=for-the-badge" alt="Release 1.4.1-beta.5"></a>
<a href="https://github.com/MozzarellaCheesee/nami/releases"><img src="https://img.shields.io/github/downloads/MozzarellaCheesee/nami/total?style=for-the-badge&label=downloads&color=1F2328" alt="Downloads"></a>
<a href="https://github.com/MozzarellaCheesee/nami/stargazers"><img src="https://img.shields.io/github/stars/MozzarellaCheesee/nami?style=for-the-badge&color=2B5B84" alt="Stars"></a>
<a href="https://github.com/MozzarellaCheesee/nami/issues"><img src="https://img.shields.io/github/issues/MozzarellaCheesee/nami?style=for-the-badge&color=1F2328" alt="Issues"></a>

<br/>

<img src="https://img.shields.io/badge/Android-8.0%2B-3DDC84?style=flat-square&logo=android&logoColor=white" alt="Android 8.0+">
<img src="https://img.shields.io/badge/Windows-x64%20%7C%20ARM64-0078D4?style=flat-square&logo=windows&logoColor=white" alt="Windows">
<img src="https://img.shields.io/badge/Linux-AppImage%20%7C%20DEB%20%7C%20RPM-FCC624?style=flat-square&logo=linux&logoColor=black" alt="Linux">
<img src="https://img.shields.io/badge/Rust-server%20%2B%20core-000000?style=flat-square&logo=rust&logoColor=white" alt="Rust">
<img src="https://img.shields.io/badge/Tauri%202-desktop-24C8DB?style=flat-square&logo=tauri&logoColor=white" alt="Tauri 2">
<img src="https://img.shields.io/badge/Kotlin-Compose-7F52FF?style=flat-square&logo=kotlin&logoColor=white" alt="Kotlin">
<img src="https://img.shields.io/badge/i18n-16%20languages-31343A?style=flat-square" alt="16 languages">

<br/><br/>

<a href="https://github.com/MozzarellaCheesee/nami/releases/latest"><strong>⬇ Download Nami</strong></a>
&nbsp;&nbsp;·&nbsp;&nbsp;
<a href="https://nami-music.ru"><strong>🌊 Website</strong></a>
&nbsp;&nbsp;·&nbsp;&nbsp;
<a href="https://nami-music.ru/plugins/"><strong>🧩 Plugin Docs</strong></a>
&nbsp;&nbsp;·&nbsp;&nbsp;
<a href="https://nami-music.ru/updates/"><strong>📋 Changelog</strong></a>

</div>

<br/>

> [!NOTE]
> **Nami is free and works without an account.** Your local library, equalizer, plugins and self-hosted server are ready right out of the box.

---

## Screenshots

<table>
  <tr>
    <td align="center" width="70%">
      <img src="assets/desktop-home.jpg" alt="Nami Desktop" /><br/>
      <sub><strong>Desktop (Windows &amp; Linux)</strong> · My Wave, floating Air player &amp; Nami Link</sub>
    </td>
    <td align="center" width="30%">
      <img src="assets/android-home.png" alt="Nami Android" /><br/>
      <sub><strong>Android</strong> · My Wave &amp; live handoff from PC</sub>
    </td>
  </tr>
</table>

<details>
<summary><strong>More Android screenshots</strong></summary>
<br/>
<table>
  <tr>
    <td align="center" width="33%"><img src="assets/home.jpg" alt="Home" /><br/><sub>Home</sub></td>
    <td align="center" width="33%"><img src="assets/player.jpg" alt="Player" /><br/><sub>Player</sub></td>
    <td align="center" width="33%"><img src="assets/library.jpg" alt="Library" /><br/><sub>Library</sub></td>
  </tr>
</table>
</details>
---

## The Nami Ecosystem

<table>
  <tr>
    <td width="33%" valign="top">
      <h3>🎧 Android</h3>
      <ul>
        <li>Kotlin + Jetpack Compose + Media3</li>
        <li>Parametric EQ (speaker, Bluetooth, USB-C)</li>
        <li>USB bit-perfect (<b>beta</b>) on Android 14+</li>
        <li>Lyrics, furigana, romaji &amp; karaoke</li>
        <li>Auto playlist covers &amp; widgets</li>
      </ul>
    </td>
    <td width="34%" valign="top">
      <h3>🖥️ Windows &amp; Linux</h3>
      <ul>
        <li>Tauri 2 + React + native Rust audio engine</li>
        <li>WASAPI exclusive, ASIO, ALSA <code>hw:</code> (<b>beta</b>)</li>
        <li>DSD/DoP, mini player &amp; Air UI</li>
        <li>Drag &amp; Drop and automatic folder watching</li>
        <li>AMOLED, Midnight Sakura &amp; Cyber AMOLED themes</li>
      </ul>
    </td>
    <td width="33%" valign="top">
      <h3>🦀 Nami Server</h3>
      <ul>
        <li>Rust + Axum + SQLite + Docker</li>
        <li>Byte-for-byte original streaming with Range</li>
        <li>Opus/AAC transcoding &amp; optional HLS</li>
        <li>Durable multi-device sync</li>
        <li>Jam sessions, guest links &amp; OpenSubsonic</li>
      </ul>
    </td>
  </tr>
</table>

---

## Features

<table>
  <tr>
    <td width="50%" valign="top">
      <h4>🎚 Audio &amp; DSP</h4>
      Parametric EQ, <b>AutoEQ</b> preset import, Sound Moods (<code>Slowed + Reverb</code>, <code>Speed Up</code>, <code>Bass Boost</code>, <code>8D</code>, <code>Lo-Fi</code>), Freesound ambient layers, BPM/key detection, A–B loops, gapless and crossfade.
    </td>
    <td width="50%" valign="top">
      <h4>📂 Local library</h4>
      Works completely without a server. Drag &amp; Drop, smart deduplication, moved/renamed file detection, automatic folder watching, smart playlists, tag editor and backups.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h4>🌐 Search &amp; import</h4>
      Stream and download from YouTube, SoundCloud and Deezer. Import playlists from Spotify, Yandex Music, SoundCloud, YouTube, Deezer and Exportify CSV. Deezer charts with original ordering.
    </td>
    <td width="50%" valign="top">
      <h4>🔄 Sync &amp; Nami Link</h4>
      Persistent offline queue that survives restarts. Separate caches per server and user. Playback handoff and two-way audio effects sync in remote mode.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h4>🎮 <code>osu!</code> mode &amp; OWC</h4>
      Supports <code>osu!stable</code> and <code>osu!lazer</code>, beatmap browser, <code>NM / HT / DT / NC</code> mods, video &amp; storyboards, <b>Skillset Analyzer</b> in profiles, OWC mappools (<code>2013–2026</code>), VODs and <code>osu!live</code>.
    </td>
    <td width="50%" valign="top">
      <h4>🧩 Plugins v1</h4>
      Sandboxed plugins with permissions and settings. Built-in: AutoEQ, OBS Now Playing, Pomodoro, LRCLIB Plus, <code>osu!</code> Autopause. Docs: <a href="https://nami-music.ru/plugins/">nami-music.ru/plugins</a>.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h4>🎤 Lyrics &amp; languages</h4>
      Synced LRC lyrics, Japanese furigana &amp; romaji, translation (DeepL / ML Kit), word-by-word karaoke (<b>beta</b>). Fully localized into <b>16 languages</b>.
    </td>
    <td width="50%" valign="top">
      <h4>🏅 Badges &amp; customization</h4>
      Listener achievements, redeem codes, themes, theme-adaptive logo and splash screen, quote cards and listening recaps.
    </td>
  </tr>
</table>

---

## Quick Install

### Apps

| Platform | Format | Link |
|---|---|---|
| **Windows** `x64` / `ARM64` | NSIS / MSI | [Download latest release](https://github.com/MozzarellaCheesee/nami/releases/latest) |
| **Linux** `x86_64` / `ARM64` | `AppImage`, `DEB`, `RPM` | [Download latest release](https://github.com/MozzarellaCheesee/nami/releases/latest) |
| **Nix / NixOS** `x86_64` / `ARM64` | Flake (`nami`, `shiosai`, `nami-server`) | `nix run github:MozzarellaCheesee/nami#nami` |
| **Android** `8.0+` | APK | [Download latest release](https://github.com/MozzarellaCheesee/nami/releases/latest) |

### Nix / NixOS

Install the official release packages directly. The application source is not used.

```bash
nix run github:MozzarellaCheesee/nami#nami
nix run github:MozzarellaCheesee/nami#shiosai
nix run github:MozzarellaCheesee/nami#nami-server
```

Pin `github:MozzarellaCheesee/nami` in your flake inputs and use `packages.${system}.nami` or `packages.${system}.shiosai`.
Update with `nix flake update`.

### Nami Server

<details>
<summary><strong>Linux / macOS — one-line install</strong></summary>

```bash
curl -fsSL https://raw.githubusercontent.com/MozzarellaCheesee/nami/main/install.sh | bash
```

</details>

<details>
<summary><strong>Windows (PowerShell) — one-line install</strong></summary>

```powershell
irm https://raw.githubusercontent.com/MozzarellaCheesee/nami/main/install.ps1 | iex
```

</details>

---

<div align="center">

<sub>
  <strong>Nami</strong> — built for people who own their music.<br/>
  <a href="https://nami-music.ru">Website</a> ·
  <a href="https://nami-music.ru/plugins/">Plugin docs</a> ·
  <a href="https://nami-music.ru/updates/">Changelog</a> ·
  <a href="https://github.com/MozzarellaCheesee/nami/issues">Report an issue</a>
</sub>

</div>
