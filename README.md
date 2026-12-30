<div align="right">
  <strong>Русский</strong> · <a href="README.en.md">English</a>
</div>

<div align="center">

<br/>

<img src="assets/icon-wave.png" width="128" alt="Nami" />

# Nami

### **your music, your day.**

Локальный музыкальный плеер для **Android**, **Windows** и **Linux** с опциональным self-hosted сервером на **Rust**.<br/>
FLAC & Hi-Res · тексты и караоке · параметрический EQ · режим `osu!` · плагины — **без обязательного облака**.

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
<img src="https://img.shields.io/badge/i18n-16%20языков-31343A?style=flat-square" alt="16 languages">

<br/><br/>

<a href="https://github.com/MozzarellaCheesee/nami/releases/latest"><strong>⬇ Скачать Nami</strong></a>
&nbsp;&nbsp;·&nbsp;&nbsp;
<a href="https://nami-music.ru"><strong>🌊 Сайт</strong></a>
&nbsp;&nbsp;·&nbsp;&nbsp;
<a href="https://nami-music.ru/plugins/"><strong>🧩 Дока по плагинам</strong></a>
&nbsp;&nbsp;·&nbsp;
<a href="https://nami-music.ru/updates/"><strong>📋 Changelog</strong></a>

</div>

<br/>

> [!NOTE]
> **Nami бесплатна и работает без аккаунта.** Локальная библиотека, эквалайзер, плагины и свой сервер доступны сразу после установки.

---

## Скриншоты

<table>
  <tr>
    <td align="center" width="70%">
      <img src="assets/desktop-home.jpg" alt="Nami Desktop" /><br/>
      <sub><strong>Desktop (Windows &amp; Linux)</strong> · «Моя волна», плавающий плеер Air и Nami Link</sub>
    </td>
    <td align="center" width="30%">
      <img src="assets/android-home.png" alt="Nami Android" /><br/>
      <sub><strong>Android</strong> · «Моя волна» и передача с ПК</sub>
    </td>
  </tr>
</table>

<details>
<summary><strong>Ещё скриншоты Android</strong></summary>
<br/>
<table>
  <tr>
    <td align="center" width="33%"><img src="assets/home.jpg" alt="Главная" /><br/><sub>Главная</sub></td>
    <td align="center" width="33%"><img src="assets/player.jpg" alt="Плеер" /><br/><sub>Плеер</sub></td>
    <td align="center" width="33%"><img src="assets/library.jpg" alt="Библиотека" /><br/><sub>Библиотека</sub></td>
  </tr>
</table>
</details>
---

## Экосистема Nami

<table>
  <tr>
    <td width="33%" valign="top">
      <h3>🎧 Android</h3>
      <ul>
        <li>Kotlin + Jetpack Compose + Media3</li>
        <li>Параметрический EQ (динамик, Bluetooth, USB-C)</li>
        <li>USB bit-perfect (<b>бета</b>) на Android 14+</li>
        <li>Тексты, фуригана, ромадзи и караоке</li>
        <li>Автообложки плейлистов и виджеты</li>
      </ul>
    </td>
    <td width="34%" valign="top">
      <h3>🖥️ Windows & Linux</h3>
      <ul>
        <li>Tauri 2 + React + нативный движок Rust</li>
        <li>WASAPI exclusive, ASIO, ALSA <code>hw:</code> (<b>бета</b>)</li>
        <li>DSD/DoP, мини-плеер и режим Air</li>
        <li>Drag & Drop и автослежение за папками</li>
        <li>Темы AMOLED, Midnight Sakura, Cyber AMOLED</li>
      </ul>
    </td>
    <td width="33%" valign="top">
      <h3>🦀 Nami Server</h3>
      <ul>
        <li>Rust + Axum + SQLite + Docker</li>
        <li>Побайтовая отдача оригинала с Range</li>
        <li>Транскод Opus/AAC и опциональный HLS</li>
        <li>Надёжная синхронизация устройств</li>
        <li>Jam-сессии, гости и OpenSubsonic</li>
      </ul>
    </td>
  </tr>
</table>

---

## Возможности

<table>
  <tr>
    <td width="50%" valign="top">
      <h4>🎚 Звук и DSP</h4>
      Параметрический эквалайзер, импорт пресетов <b>AutoEQ</b>, звуковые эффекты (<code>Slowed + Reverb</code>, <code>Speed Up</code>, <code>Bass Boost</code>, <code>8D</code>, <code>Lo-Fi</code>), эмбиент Freesound, BPM/тональность, петли A–B, gapless и кроссфейд.
    </td>
    <td width="50%" valign="top">
      <h4>📂 Локальная библиотека</h4>
      Работает полностью без сервера. Drag & Drop, умное объединение источников без дублей, распознавание перемещённых файлов, умные плейлисты, редактор тегов и резервные копии.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h4>🌐 Поиск и импорт</h4>
      Стриминг и скачивание из YouTube, SoundCloud и Deezer. Импорт плейлистов из Spotify, Яндекс Музыки, SoundCloud, YouTube, Deezer и Exportify CSV. Чарты Deezer с оригинальным порядком.
    </td>
    <td width="50%" valign="top">
      <h4>🔄 Синхронизация и Nami Link</h4>
      Офлайн-очередь, которая переживает перезапуск приложения. Раздельные кэши для серверов и пользователей. Передача воспроизведения и двусторонняя синхронизация эффектов в режиме пульта.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h4>🎮 Режим <code>osu!</code> и OWC</h4>
      Поддержка <code>osu!stable</code> и <code>osu!lazer</code>, поиск карт, моды <code>NM / HT / DT / NC</code>, видео и сториборды, <b>Skillset Analyzer</b> в профиле, маппулы OWC (<code>2013–2026</code>), VOD и <code>osu!live</code>.
    </td>
    <td width="50%" valign="top">
      <h4>🧩 Плагины v1</h4>
      Изолированные плагины с правами и настройками. Встроенные: AutoEQ, OBS Now Playing, Pomodoro, LRCLIB Plus, <code>osu!</code> Autopause. Документация: <a href="https://nami-music.ru/plugins/">nami-music.ru/plugins</a>.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h4>🎤 Тексты и языки</h4>
      Синхронизированные LRC, японская фуригана и ромадзи, перевод (DeepL / ML Kit), пословное караоке (<b>бета</b>). Интерфейс полностью переведён на <b>16 языков</b>.
    </td>
    <td width="50%" valign="top">
      <h4>🏅 Бейджи и кастомизация</h4>
      Достижения слушателя, redeem-коды, темы, адаптивный логотип и заставка загрузки под выбранную тему, карточки цитат и итоги прослушивания.
    </td>
  </tr>
</table>

---

## Быстрая установка

### Приложения

| Платформа | Формат | Ссылка |
|---|---|---|
| **Windows** `x64` / `ARM64` | NSIS / MSI | [Скачать последний релиз](https://github.com/MozzarellaCheesee/nami/releases/latest) |
| **Linux** `x86_64` / `ARM64` | `AppImage`, `DEB`, `RPM` | [Скачать последний релиз](https://github.com/MozzarellaCheesee/nami/releases/latest) |
| **Nix / NixOS** `x86_64` / `ARM64` | Flake (`nami`, `shiosai`, `nami-server`) | `nix run github:MozzarellaCheesee/nami#nami` |
| **Android** `8.0+` | APK | [Скачать последний релиз](https://github.com/MozzarellaCheesee/nami/releases/latest) |

### Nix / NixOS

Установка приложений напрямую из официального релиза. Исходный код приложения не используется.

```bash
nix run github:MozzarellaCheesee/nami#nami
nix run github:MozzarellaCheesee/nami#shiosai
nix run github:MozzarellaCheesee/nami#nami-server
```

Для закрепления в системе добавьте `github:MozzarellaCheesee/nami` в `inputs` своего flake и используйте `packages.${system}.nami` или `packages.${system}.shiosai`.
Обновление выполняется командой `nix flake update`.

### Nami Server

<details>
<summary><strong>Linux / macOS — установка одной командой</strong></summary>

```bash
curl -fsSL https://raw.githubusercontent.com/MozzarellaCheesee/nami/main/install.sh | bash
```

</details>

<details>
<summary><strong>Windows (PowerShell) — установка одной командой</strong></summary>

```powershell
irm https://raw.githubusercontent.com/MozzarellaCheesee/nami/main/install.ps1 | iex
```

</details>

---

<div align="center">

<sub>
  <strong>Nami</strong> — сделано для тех, кто любит свою музыку.<br/>
  <a href="https://nami-music.ru">Сайт</a> ·
  <a href="https://nami-music.ru/plugins/">Документация плагинов</a> ·
  <a href="https://nami-music.ru/updates/">История изменений</a> ·
  <a href="https://github.com/MozzarellaCheesee/nami/issues">Сообщить о проблеме</a>
</sub>

</div>
