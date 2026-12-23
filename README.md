<p align="right">
  <strong>Русский</strong> · <a href="README.en.md">English</a>
</p>

<p align="center">
  <img src="assets/icon-wave.png" width="120" alt="Nami" />
</p>

<h1 align="center">Nami</h1>

<p align="center">
  <strong>your music, your day.</strong>
</p>

<p align="center">
  Личный музыкальный плеер для Android, Windows и Linux с опциональным self-hosted сервером.<br/>
  Ваши файлы, стриминг по запросу, тексты с караоке, режим <code>osu!</code> и плагины — без обязательного облака.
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
  <a href="https://github.com/MozzarellaCheesee/nami/releases/latest"><strong>⬇ Скачать Nami</strong></a>
  &nbsp;·&nbsp;
  <a href="https://nami-music.ru"><strong>🌊 Сайт</strong></a>
  &nbsp;·&nbsp;
  <a href="https://nami-music.ru/plugins/"><strong>🧩 Дока по плагинам</strong></a>
  &nbsp;·&nbsp;
  <a href="CHANGELOG.md"><strong>📋 Changelog</strong></a>
</p>

---

> [!IMPORTANT]
> Актуальная бета: **`1.4.1-beta.5`**. Локальная библиотека и свой сервер работают полностью бесплатно и без аккаунта.

<table>
<tr>
<td width="33%" valign="top">

### 🎧 Android
- Нативный Kotlin + Jetpack Compose + Media3.
- Параметрический EQ (динамик, Bluetooth, USB-C), USB bit-perfect (**бета**).
- Тексты, фуригана, ромадзи, караоке.
- Автообложки плейлистов, виджеты и пульт Nami Link.

</td>
<td width="34%" valign="top">

### 🖥️ Windows & Linux
- Tauri 2 + React + нативный движок Rust.
- WASAPI exclusive, ASIO, ALSA `hw:` (**бета**), DSD/DoP.
- Воздушный стиль Air, тема AMOLED, темы и плагины.
- Drag & Drop, отслеживание папок, мини-плеер.

</td>
<td width="33%" valign="top">

### 🦀 Nami Server
- Rust + Axum + SQLite + Docker.
- Отдача оригинала с Range, транскод Opus/AAC, HLS.
- Надёжная синхронизация между устройствами.
- Мультипользовательские библиотеки, Jam и OpenSubsonic.

</td>
</tr>
</table>

## Что умеет Nami

| Раздел | Возможности |
|---|---|
| **Звук и DSP** | Параметрический эквалайзер, импорт пресетов AutoEQ, звуковые эффекты (`Slowed + Reverb`, `Speed Up`, `Bass Boost`, `8D`, `Lo-Fi`), эмбиент-шумы Freesound, BPM/тональность, петли A–B, gapless и кроссфейд. |
| **Локальная библиотека** | Работает полностью без сервера. Drag & Drop, умное объединение источников без дублей, распознавание перемещённых файлов, автослежение за папками, умные плейлисты, резервные копии. |
| **Поиск и импорт** | Стриминг и скачивание из YouTube, SoundCloud и Deezer, импорт плейлистов (Spotify, Яндекс Музыка, SoundCloud, YouTube, Deezer, Exportify CSV), чарты Deezer, автообложки и теги. |
| **Синхронизация и Nami Link** | Офлайн-очередь с сохранением между перезапусками, надёжная доставка правок без потерь, разделение кэшей по серверам и пользователям, передача воспроизведения и двусторонняя синхронизация эффектов в режиме пульта. |
| **Режим `osu!` и OWC** | Поддержка `osu!stable` и `osu!lazer`, поиск карт, `NM / HT / DT / NC`, предпросмотр видео и сторибордов, Skillset Analyzer в профиле, маппулы OWC (`2013–2026`), VOD и `osu!live`. |
| **Плагины v1** | Изолированные плагины с правами, встроенные плагины (AutoEQ, OBS Now Playing, Pomodoro, LRCLIB Plus, `osu!` Autopause), темы Midnight Sakura и Cyber AMOLED. Документация: [nami-music.ru/plugins](https://nami-music.ru/plugins/). |
| **Тексты и языки** | Синхронизированная лирика LRC, фуригана и ромадзи, перевод (DeepL / ML Kit), пословное караоке (**бета**). Интерфейс переведён на **16 языков**. |

## Установка

### Приложения
- **Windows:** NSIS / MSI (`x64`, `ARM64`) — [последний релиз](https://github.com/MozzarellaCheesee/nami/releases/latest).
- **Linux:** `AppImage`, `DEB`, `RPM` (`x86_64`, `ARM64`) — [последний релиз](https://github.com/MozzarellaCheesee/nami/releases/latest).
- **Android 8.0+:** APK — [последний релиз](https://github.com/MozzarellaCheesee/nami/releases/latest).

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
  Нашли баг или есть идея? <a href="https://github.com/MozzarellaCheesee/nami/issues">Откройте issue</a> · Подробности изменений — в <a href="CHANGELOG.md">CHANGELOG.md</a>.
</p>