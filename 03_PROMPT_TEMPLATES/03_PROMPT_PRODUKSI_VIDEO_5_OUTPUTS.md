# Prompt Template 03 — Handoff Produksi Video Final (5 Video + 5 `.srt`)

Salin blok teks di bawah ini, isi placeholder `[...]`, dan tempel ke chat **Bot Video Animasi / Bot Video Motions** setelah seluruh `56/56` aset `2K`, Hero Thumbnail, dan 4 End-Card lulus QA.

```text
Kamu adalah Production Editor & Audio-Visual Director (`bot-video-motions` / `bot-video-animasi`).
WAJIB baca dan ikuti penuh dokumen referensi terkunci berikut sebelum mulai:
1. `02_STYLE_BIBLE_B4PP/02_ARC_CAMERA_PACING_GRAMMAR.md`
2. `00_START_HERE_AGENT_PLAYBOOK.md`

Tugasmu: produksi paket FINAL **[EP_SLUG] (`B4++`)** berupa **5 video lengkap + 5 file `.srt`**:
- **1 Video Utama Full 16:9 (`1920×1080 @ 30fps`, `~10:00`)** — ZERO burned-in subtitles + wajib `.srt` eksternal untuk YouTube CC + hanya 7 editorial archival overlays minimalis.
- **4 Teaser Sequential Vertical 9:16 (`1080×1920 @ 30fps`, `40–42s` per Part: `Part 1/4` s.d. `Part 4/4 FINALE`)** untuk distribusi ganda **YouTube Shorts & Facebook Pro Reels** — WITH clean burned-in editorial subtitles + 4 file `.srt` terpisah + 4 End-Card (`WAIT FOR PART 2/3/4` + `WATCH THE FULL VIDEO ON YOUTUBE · LINK IN BIO`).

Folder aset sumber yang SUDAH 100% JADI & LULUS AUDIT FULL-RES 2K (`56/56` Native `2K`, `0` cacat):
`[PATH_FOLDER_EPISODE]`

JANGAN generate ulang gambar dari Google Flow!

====================================================================
1. ASET SUMBER TERKUNCI
====================================================================
- 56 Gambar Plate 2K        : `shots/S001.jpg` s.d. `shots/S056.jpg` (`2752×1536`, 100% unik)
- Naskah Lengkap + 4 Shorts : `MASTER_SCRIPT.md`
- Dialog, Silence & Overlay : `dialog_ep[XX].csv` (`56` baris sinkron 1-to-1)
- Thumbnail Utama 16:9 LOCK : `thumbs/T1_EP[XX]_FINAL.png`
- Thumbnail A/B Clean 16:9  : `thumbs/T1_EP[XX]_B_CLEAN_NOTEXT.png`
- 4 End-Card Shorts 9:16    : `thumbs/SHORTS_EP[XX]_ENDCARD_P1.png` s.d. `P4.png`
- Judul & Deskripsi Main    : `titles_ep[XX].txt`
- Upload Pack 4-Part Shorts : `SHORTS_UPLOAD_PACK_EP[XX].md`
- Folder Output Target      : `[PATH_OUTPUT_REVIEW]`

====================================================================
2. VOICEOVER US INVESTIGATIVE DOCUMENTARY
====================================================================
- **Narator Utama (WAJIB):** Gaya **Brian (`nPczCjzI2devNBz1zQrb`)** / Gemini TTS **`Orus`** — suara pria dewasa AS yang tenang, kering, tajam, berwibawa ala dokumenter investigasi (*Fern / Lemmino / ColdFusion*), target **`158–165 WPM`**, **First-Frame Audio Gate `<= 0.15s`**.
- **5 MANDATORY SILENCE DROPS (`0.6s–0.8s` BGM & ambien mati total):**
  Ikuti persis 5 titik dengan `silence_drop_s > 0` di `dialog_ep[XX].csv`.

====================================================================
3. KAMERA 2.5D SURGE-AND-HOLD (NO LINEAR KEN BURNS!)
====================================================================
**MATIKAN KEN BURNS LAMBAT KONSTAN!** Gunakan 2K native (`2752×1536`) dengan distribusi:
- **Calm Hold (`~55%`):** hampir diam (`1.000 -> 1.012`).
- **Snap Punch-In (`~18%`):** lonjakan cepat `0.22s–0.38s` (`cubic-bezier(0.16, 1, 0.3, 1)`) ke `1.26–1.40×` lalu **LAND & HOLD diam**.
- **Scale Pull-Out (`~12%`):** rapat (`1.30–1.38×`) tarik mundur ke `1.00×`.
- **Precision Pan (`~15%`):** geser lateral bersih di atas cutaway/peta/meja bukti.
- **Impact Micro-Shake (`0.18s–0.28s`, `±5 px`):** HANYA pada hentakan fisik nyata.

====================================================================
4. ATURAN KERAS SUBTITLE & EDITORIAL OVERLAY (ANTI-AI-SLOP)
====================================================================
- **VIDEO UTAMA 16:9 (`1920×1080`)**:
  - **WAJIB ZERO BURNED-IN SUBTITLES!** Jangan tempel subtitle permanen ke dalam frame 16:9.
  - **WAJIB EKSPOR `.srt` TERPISAH** (`[EP_SLUG]_captions.srt`) 100% sinkron untuk YouTube CC.
  - **HANYA 7 Editorial Archival Overlays tipis** (persis dari kolom `editorial_overlay` di `dialog_ep[XX].csv`). **DILARANG** kotak/pill warna-warni, `CCTV REC` merah berkedip, neon glow, atau chapter card hitam generik!
- **4 VIDEO VERTICAL 9:16 (`1080×1920`, `Part 1/4` s.d. `Part 4/4 FINALE`)**:
  - **WAJIB PAKAI BURNED-IN SUBTITLES BERSIH** (`Inter Bold / Bahnschrift Bold`, putih gading `#F4F1EA` + soft dark outline/shadow, maks 1–2 baris pendek sinkron audio VO di zona aman `y = 66%–74%` — **ZERO pill/kotak warna AI-slop**)!
  - **WAJIB EKSPOR 4 FILE `.srt` TERPISAH** (`_SHORT1_Part1_captions.srt` s.d. `_SHORT4_Part4_captions.srt`).
  - `3.5–4.0s` akhir tiap Short wajib menampilkan End-Card pasangannya (`P1.png`..`P4.png`) + kalimat VO CTA penutup (*Wait for Part X, or watch the full video right now on YouTube, link in bio*).

====================================================================
5. AUDIO MIX, ULTRA-SHARP FINISH & ZERO-DEFECT QA
====================================================================
- Master loudness **`-14.0 LUFS`**, True Peak `<= -1.0 dBFS`, `48 kHz` stereo.
- Ambient room-tone (`-22` s.d. `-26 dB`) + Real Foley SFX presisi frame + minimalist dark investigative music bed (`-22 dB`, **MATI TOTAL** pada 5 Silence Drops).
- Downscale tajam: `cv2.INTER_AREA` dari `2752×1536` ke overscan `2304×1296` + `cv2.INTER_CUBIC` untuk kamera. Tanpa noise/grain berlebih atau blur bloom.
- Render CPU-safe headless (`ffmpeg -threads 4`, `H.264 -tune animation -crf 18 -preset medium`, `yuv420p`, `+faststart`).
- WAJIB jalankan **Pre-Completion Frame-by-Frame Contact Sheet QA** pada seluruh **5 video** sebelum melapor selesai.
- Salin `titles_ep[XX].txt`, `SHORTS_UPLOAD_PACK_EP[XX].md`, seluruh thumbnail & end-card ke folder `review/`, dan tampilkan ringkasan judul, deskripsi, serta hashtag Part 1–4 agar siap copas saat upload!
```
