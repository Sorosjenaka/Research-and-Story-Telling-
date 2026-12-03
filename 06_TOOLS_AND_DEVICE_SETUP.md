# 06 — Daftar Lengkap Repo GitHub, Tools, MCP & Panduan Setup Device Baru

Dokumen ini mencatat **seluruh repositori GitHub, CLI, MCP Server, dan skill** yang terpasang di workstation produksi utama, agar saat Anda berpindah laptop/PC baru, Anda cukup memberikan link repo ini ke AI Agent baru dan menyuruhnya: **"Install semua tools di `06_TOOLS_AND_DEVICE_SETUP.md` di device baru ini."**

---

## 1. Runtime & Core CLI Dasar (WAJIB Instal Pertama)

| Tool | Fungsi Utama | Instalasi Cepat (Windows PowerShell / macOS / Linux) |
| :--- | :--- | :--- |
| **Git** | Clone & sinkronisasi seluruh repo | Windows: `winget install Git.Git` · macOS: `brew install git` |
| **Python 3.12+** | Skrip QA `2K`, thumbnail, end-card, `rea-video`, `earshot`, compositing | Windows: `winget install Python.Python.3.12` · lalu `pip install pillow opencv-python numpy requests` |
| **Node.js 22+ LTS** | Remotion, HyperFrames, Three.js, Playwright, OpenDesign, `agy-fast` | Windows: `winget install OpenJS.NodeJS.LTS` · macOS: `brew install node` |
| **FFmpeg** | Render CPU-safe (`-threads 4`), normalisasi `-14.0 LUFS`, mux audio/video | Windows: `winget install Gyan.FFmpeg` · macOS: `brew install ffmpeg` |
| **yt-dlp** (`https://github.com/yt-dlp/yt-dlp`) | Riset viral YouTube tanpa API key, *Most-Replayed Retention Heatmap*, transkrip & thumbnail | `pip install -U yt-dlp` (atau `winget install yt-dlp.yt-dlp`) |

---

## 2. Daftar Lengkap Repo GitHub untuk Riset, Storytelling, Forensik & Memori AI

### A. WAJIB untuk Workspace `RESEARCH` (Riset, Forensik, Naskah & Audit)

| # | Nama Tool / Skill | Link GitHub Resmi | Fungsi dalam Workflow Kita | Cara Pasang Ringkas |
| :---: | :--- | :--- | :--- | :--- |
| 1 | **`rea-video`** | https://github.com/JuneYaooo/rea-video | Bedah video referensi shot-by-shot (`VIDEO.md`), deteksi cut, separasi stem audio, contact sheet `tiles`, & *remake compare*. | `git clone https://github.com/JuneYaooo/rea-video.git ~/.rea-video` lalu buat `.venv` & `pip install -e .` |
| 2 | **`moodreel`** | https://github.com/gnipbao/moodreel | Distilasi gaya visual, kamera, ritme, & palet warna dari referensi video/gambar (`moodreel origin/camera/dossier`). | `git clone https://github.com/gnipbao/moodreel.git ~/.moodreel` lalu ikuti README instalasinya |
| 3 | **`open-seo` (`deslop`)** | https://github.com/every-app/open-seo | Sumber skill **`deslop`** (hapus 100% pola bahasa AI agar narasi terdengar manusia asli) & riset keyword/kompetitor tanpa API key. | Clone / salin `.agents/skills/deslop` & skill riset ke folder skills agent |
| 4 | **`stickman-video-director`** | https://github.com/kaomei/stickman-video-director | Fondasi skill `directing-stickman-videos` (`B4` / `B4++` stickman narrative, visual state, & audio direction). | Pasang skill ke `~/.gemini/config/skills/` atau `~/.claude/skills/` |
| 5 | **`codebase-memory-mcp`** | https://github.com/DeusData/codebase-memory-mcp | MCP Server memori graf lokal (Pure C, 0 API key) untuk mengindeks seluruh naskah, kode & dokumen kerja agar AI anti-amnesia. | Unduh binary rilis dari GitHub Releases, lalu daftarkan di `mcp_config.json` |
| 6 | **`agy-fast`** | https://github.com/INK-Q/agy-fast | Plugin percepatan batch-search, outline, & multi-edit untuk menghemat token & waktu di Antigravity/AI agent. | Pasang via plugin/repo sesuai README `INK-Q/agy-fast` |

---

### B. WAJIB untuk Sound Design & Real Foley SFX (Video Production)

| # | Nama Tool / Skill | Link GitHub Resmi | Fungsi dalam Workflow Kita | Cara Pasang Ringkas |
| :---: | :--- | :--- | :--- | :--- |
| 7 | **`earshot`** | https://github.com/Leonxlnx/earshot | 922 desain SFX foley/UI/ambience/motion CPU-only (`earshot make`, `earshot build`) berbasis rekaman public-domain nyata. | `git clone https://github.com/Leonxlnx/earshot.git ~/.tools/earshot` lalu buat `.venv` & `pip install -e .` |
| 8 | **`Clipwing/skills` (`real-sfx`)** | https://github.com/Clipwing/skills | 78 CC0 UI SFX bawaan, mixing presisi frame (`mix.py --voice-safe --duck`), pitch-fitting, dan konversi HyperFrames ke After Effects. | `git clone https://github.com/Clipwing/skills.git ~/.tools/clipwing-skills` lalu salin folder skills-nya |
| 9 | **`WordPress/openverse`** | https://github.com/WordPress/openverse | API publik gratis tanpa API key (`api.openverse.org/v1`) untuk mengunduh foley SFX CC0 nyata (Freesound/Wikimedia) & musik bebas royalti. | Tidak perlu clone wajib — akses langsung lewat HTTP API `https://api.openverse.org/v1/audio/` |

---

### C. WAJIB untuk Animasi, Motion Graphics, Video Compositing & Design Studio

| # | Nama Tool / Skill | Link GitHub Resmi | Fungsi dalam Workflow Kita | Cara Pasang Ringkas |
| :---: | :--- | :--- | :--- | :--- |
| 10 | **`hyperframes`** | https://github.com/heygen-com/hyperframes | Render HTML/CSS/GSAP/Three.js menjadi video frame-accurate + ~450 komponen registry siap pakai. | `npm install -g hyperframes` (atau `npx hyperframes`) + pasang skill dari repo |
| 11 | **`open-design`** | https://github.com/nexu-io/open-design | Studio desain lokal + 151 sistem desain (`DESIGN.md`) + `od` CLI & MCP Server untuk poster, thumbnail, deck, & UI. | `git clone https://github.com/nexu-io/open-design.git ~/.agent_repos/open-design` lalu install & daftarkan MCP `od.mjs mcp` |
| 12 | **`claude-animation-skills`** | https://github.com/artemnovitckii/claude-animation-skills | Paket skill animasi profesional (`GSAP`, `Three.js`, `Theatre.js`, `Anime.js`, `Motion Canvas`). | `git clone https://github.com/artemnovitckii/claude-animation-skills.git ~/.agent_repos/claude-animation-skills` |
| 13 | **`impeccable`** | https://github.com/pbakaus/impeccable | Skill polish desain visual & antarmuka kelas editorial (`impeccable-design-polish`). | Pasang skill dari repo ke folder skills agent |
| 14 | **`storytold/effectcraft`** | https://github.com/storytold/effectcraft | Motion graphics & compositing headless pure-Rust + MCP Server (`effectcraft-cli mcp`, CPU-safe tanpa `--gpu`). | Unduh portable binary dari GitHub Releases -> ekstrak ke `~/.storytold/bin/effectcraft/` -> daftarkan di `mcp_config.json` |
| 15 | **`storytold/filmcraft`** | https://github.com/storytold/filmcraft | Video editor NLE multitrack pure-Rust + MCP Server (`filmcraft-cli mcp`, export wajib `--gpu-rendering off`). | Unduh portable binary dari GitHub Releases -> ekstrak ke `~/.storytold/bin/filmcraft/` -> daftarkan di `mcp_config.json` |
| 16 | **Storytold Craft Suite Lainnya** *(SoundCraft, VectorCraft, TextureCraft, SolidCraft)* | https://github.com/storytold (`soundcraft`, `vectorcraft`, `texturecraft`) & https://github.com/bherbruck/solidcraft | DAW headless (`soundcraft-cli`), SVG/brand mark (`vectorcraft-cli`), tekstur PBR (`texturecraft-cli`), dan 3D CAD (`solidcraft`). | Unduh portable CLI binary masing-masing dari Releases ke `~/.storytold/bin/` |

---

## 3. Layanan Web & API Eksternal yang Dipakai (Login Sendiri di Device Baru)

> **PERINGATAN KEAMANAN**: Repo ini **TIDAK** menyimpan API key, cookie, atau password apa pun. Siapkan akun/key Anda secara lokal di file `.env.local` (di-ignore Git) pada device baru:

1. **Google Flow (`https://flow.google.com`)**:
   - Untuk generasi gambar `B4++` (`Gambar · 16:9 · Nano Banana 2.1 · x1`, **wajib download `2K Resolusi ditingkatkan`**).
   - Login akun Google Anda secara manual di browser device baru.
2. **Text-to-Speech (TTS) untuk Bot Produksi Video**:
   - **ElevenLabs** (suara `Brian` — ID `nPczCjzI2devNBz1zQrb`, model `eleven_multilingual_v2`), ATAU
   - **Gemini TTS** (suara `Orus`).
   - Simpan API key Anda hanya di `.env.local` lokal di device baru (jangan pernah commit ke GitHub!).

---

## 4. Contoh Struktur `mcp_config.json` di Device Baru (Tanpa Secret)

Sesuaikan `<USER>` dengan username Windows/macOS/Linux Anda:

```json
{
  "mcpServers": {
    "codebase-memory-mcp": {
      "command": "C:\\Users\\<USER>\\.codebase-memory-mcp\\codebase-memory-mcp.exe",
      "args": []
    },
    "open-design": {
      "command": "node",
      "args": [
        "C:\\Users\\<USER>\\.agent_repos\\open-design\\apps\\daemon\\bin\\od.mjs",
        "mcp",
        "--daemon-url",
        "http://127.0.0.1:7456"
      ]
    },
    "effectcraft": {
      "command": "C:\\Users\\<USER>\\.storytold\\bin\\effectcraft\\effectcraft-cli.exe",
      "args": ["mcp"]
    },
    "filmcraft": {
      "command": "C:\\Users\\<USER>\\.storytold\\bin\\filmcraft\\filmcraft-cli.exe",
      "args": ["mcp"]
    }
  }
}
```

---

## 5. Prompt 1-Klik untuk Menyuruh AI Agent Setup Device Baru Otomatis

Setelah pindah ke laptop/PC baru, cukup kirim prompt ini ke AI Agent Anda:

```text
Saya baru pindah ke device baru. Tolong baca:
https://github.com/Sorosjenaka/Research-and-Story-Telling-/blob/main/06_TOOLS_AND_DEVICE_SETUP.md

Cek tools apa saja yang belum terpasang di device ini (Git, Python + Pillow/OpenCV, Node.js, FFmpeg, yt-dlp, rea-video, moodreel, open-seo/deslop, earshot, Clipwing/skills, codebase-memory-mcp, hyperframes, open-design, dan Storytold Craft CLIs), lalu bantu saya menginstal semuanya secara bertahap dan laporkan status masing-masing setelah siap.
```
