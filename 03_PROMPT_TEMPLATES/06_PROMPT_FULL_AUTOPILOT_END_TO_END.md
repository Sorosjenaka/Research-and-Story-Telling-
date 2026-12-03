# Prompt Template 06 — FULL AUTO-PILOT END-TO-END (1 Perintah: Riset -> 56 Gambar `2K` + Parallel QC -> TTS + `.srt` -> Render 5 Video Final)

Gunakan prompt ini di **device baru / workspace produksi penuh** (yang diizinkan menjalankan browser Google Flow + TTS + render FFmpeg) agar AI Agent bekerja **otomatis dari awal sampai 5 video final siap upload** tanpa Anda harus menyuruh *"lanjut"* di setiap batch.

> **Catatan**: Jika Anda sedang memakai workspace khusus `RESEARCH` yang dibatasi tidak boleh render video, gunakan [`01_PROMPT_START_NEW_EPISODE.md`](./01_PROMPT_START_NEW_EPISODE.md) lalu oper hasilnya dengan [`03_PROMPT_PRODUKSI_VIDEO_5_OUTPUTS.md`](./03_PROMPT_PRODUKSI_VIDEO_5_OUTPUTS.md).

---

## Prompt 1-Klik Full Auto-Pilot (Siap Copy-Paste)

Ganti hanya bagian `[NOMOR]`, `[SLUG]`, dan `[TOPIK KASUS NYATA]`, lalu kirim ke AI Agent Anda:

```text
Jalankan mode **FULL AUTO-PILOT END-TO-END** mengikuti 100% aturan di repositori GitHub saya:
https://github.com/Sorosjenaka/Research-and-Story-Telling-

WAJIB baca dulu sebelum mulai:
- `00_START_HERE_AGENT_PLAYBOOK.md`
- `01_RESEARCH_AND_VIRALITY_SYSTEM/` (Fact Dossier, 4-Pillar Storytelling, Narasi Brian/Orus & DESLOP)
- `02_STYLE_BIBLE_B4PP/02_ARC_CAMERA_PACING_GRAMMAR.md` & `04_B4PP_ZERO_SKIN_SLEEVELESS_LOCK.md`
- `03_PROMPT_TEMPLATES/05_PROMPT_TURBO_FLOW_AGENT_AND_PARALLEL_QC.md`
- `06_TOOLS_AND_DEVICE_SETUP.md` (cek cepat jika ada dependency Python/FFmpeg yang kurang)

TARGET EPISODE:
- Episode ID : `EP_REBRAND[XX]_[SLUG]` (contoh: `EP_REBRAND04_bangladesh_bank_swift_2016`)
- Topik      : **[TULIS TOPIK KASUS NYATA, contoh: Bangladesh Bank $1 Billion SWIFT Typo Heist (2016)]**
- Output Akhir: **5 Video Final + 5 File `.srt` + Thumbnail + 4 End-Card + Paket Copas Upload YT Shorts & FB Pro**

====================================================================
FASE 1 — RISET FAKTA, NASKAH, 4-PART SHORTS & VIRALITY GATE
====================================================================
1. Lakukan riset web terverifikasi dan tulis `01_FACT_DOSSIER.md` (tanggal, jam, angka uang asli + inflasi, kronologi kausal, mitos yang sering salah, dan dampak modern — 100% aman monetisasi tanpa gore).
2. Tulis `MASTER_SCRIPT.md`, `dialog_ep[XX].csv` (`~56` shot, `1,550–1,680` kata, `~10:00` @ `160 WPM`), `titles_ep[XX].txt`, dan `SHORTS_UPLOAD_PACK_EP[XX].md`:
   - Terapkan **4-Pillar Storytelling** (*Story Ladder >= L4*, *Attention Trap* + *Head Fake*, *Retention by Action*, *Illusion of Novelty*), tepat **5 Mandatory Silence Drops (`0.6s–0.8s`)**, dan tepat **7 Minimalist Editorial Overlays**.
   - Terapkan **Filter DESLOP** ketat (`0` em-dash `—`, `0` klise AI *"not just X, it's Y"* / *"delve"* / *"quietly"*).
   - Sertakan **4-Part Serialized 9:16 Shorts (`Part 1/4` s.d. `Part 4/4 FINALE`, `40–42s` per Part)** + paket copas judul, deskripsi (CTA *Wait for Part X* + *Watch the full video on YouTube, link in bio*), dan 6 hashtag tertarget per Part untuk YouTube Shorts & Facebook Pro Reels.
   - Jalankan **Audit Virality 6 Dimensi** (WAJIB lulus `>= 85/100` dan tiap dimensi `>= 80`; jika kurang, auto-rewrite sampai lulus).

====================================================================
FASE 2 — RAKIT 56+1 PROMPT B4++ PRESTIGE & 6–7 FILE BATCH (9 SHOT/BATCH)
====================================================================
Tulis `prompts_ep[XX].json` (56 shot + 1 Hero Thumbnail `T1_EP[XX]_B4PP`) dan pecah ke `batch1.txt`..`batch7.txt` (**9 prompt per batch**, panjang **`150–250` kata per prompt**):
- **STANDAR VISUAL PRESTIGE EP01–EP03 (NON-NEGOTIABLE)**:
  - `tapered ligne-claire dark-charcoal ink (#121418)`, sapuan cat *gouache* bertekstur, `fine 35mm paper grain`, pencahayaan 3-plane + *rim light* lampu ruang.
  - Kepala bulat kapur putih mulus **`#F2EFE9`** (0 telinga, 0 hidung, 0 dagu manusia, **0 kulit peach/tan/pink**).
  - **Rambut & Ekspresi Kaya**: helaian rambut era-autentik bertekstur tinta (BUKAN gumpalan hitam polos) + alis & mulut ekspresif tajam sesuai emosi adegan.
  - **Prestige Sleeveless Wardrobe**: rompi jas/waistcoat ramping TANPA LENGAN di atas kerah kemeja putih & dasi gelap/berpola + aksesoris era (kacamata retro, lanyard ID, helm, jam tangan) — **DILARANG rompi abu-abu polos hambar** DAN **DILARANG lengan jas/trench/sweater tebal**!
  - **ANTI-3-TANGAN**: Wajib **`open 3/4 front view`** (DILARANG pose membelakangi kamera sambil memegang 2 benda di sisi berbeda!), maksimal 1 objek fokus per karakter, sebutkan eksplisit tugas tangan kiri & tangan kanan (`strictly TWO thin pure-black wire stick arms + bright white cartoon gloves total — NEVER 3 arms!`).
  - **ZERO HUMAN SILHOUETTES & ZERO TEXT**: Semua figur latar/jendela/bayangan pintu wajib stickman berkepala bulat; 0 huruf/angka acak di peta/toko/kalender/layar.

====================================================================
FASE 3 — EKSEKUSI PARALEL OTOMATIS (JALUR A FLOW + JALUR B AUDIO BERSAMAAN!)
====================================================================
Jalankan **Jalur A** dan **Jalur B** secara **PARALEL** agar total waktu produksi di bawah 1 jam (JANGAN berhenti di tengah batch kecuali Google Flow meminta login atau kuota harian habis!):

**JALUR A — TURBO GOOGLE FLOW LOOP (`56/56 + T1_RAW` NATIVE `2K`)**:
1. Di halaman **Grid Proyek Google Flow**, kunci preset **`Gambar · 16:9 · Nano Banana 2.1 · x1`** dan **`Agen Flow = ON`**. **DILARANG KERAS** klik masuk modal edit 1-per-1 (`"Apa yang ingin Anda ubah?"`)!
2. Loop otomatis untuk `Batch 1` s.d. `Batch 7` (9 prompt/batch):
   - Kirim **1 batch (9 prompt)** dalam 1 pesan tunggal ke Agen Flow -> tunggu **100% seluruh 9 kartu selesai di grid**.
   - **STOP BEFORE DOWNLOADING** -> tutup sidebar -> ambil **1 screenshot grid penuh (`index 0..8`)** -> potong 9 crop 2× otomatis pakai Python.
   - **LANGSUNG spawn 2 Sub-Agent QC paralel** (Auditor A cek `0..4`, Auditor B cek `5..8`) untuk mengembalikan **Tabel Sortir Instan**:
     - `PASS (DOWNLOAD 2K SEKARANG)`
     - `FAIL (SKIP — MASUK REPAIR BATCH)` + revisi prompt penyebab cacat.
   - Operator browser **SKIP semua FAIL**, unduh HANYA kartu PASS di **`2K Resolusi ditingkatkan` (`2752×1536`, `>= 2500px`, DILARANG `1K`, jeda `6–8 detik` antar klik)** -> simpan ke `shots/SXXX.jpg` -> **LANGSUNG lanjut ke batch berikutnya tanpa menunggu konfirmasi saya!**
3. Kumpulkan seluruh shot FAIL dari semua batch ke dalam **1 Repair Batch gabungan** -> QC paralel -> download `2K`.
4. Jalankan `04_PORTABLE_PYTHON_TOOLS/verify_2k_shots_and_qc_sheets.py` untuk verifikasi `56/56` unik `>= 2500px` + bangun 4 contact sheet `1920×1800` -> jalankan **2 Sub-Agent Audit Full-Res `2K` paralel** pada semua 57 aset -> poles micro-repair jika masih ada 1 cacat pun sampai **`57/57` 100% ZERO-DEFECT**.

**JALUR B — AUDIO TTS, `.SRT`, SFX & BGM (JALAN PARALEL BERSAMAAN DENGAN FLOW!)**:
1. Generate seluruh audio TTS (**Brian** ElevenLabs `nPczCjzI2devNBz1zQrb` atau **Orus** Gemini TTS, `158–165 WPM`, First-Frame Audio Gate `<= 0.15s`) untuk:
   - Video Utama 16:9 (`dialog_ep[XX].csv` + dialog karakter bila ada), DAN
   - Keempat Short 9:16 (`Part 1/4` s.d. `Part 4/4 FINALE`).
2. Buat **5 file `.srt` akurat 100% sinkron** (1 untuk Main 16:9 + 4 untuk Short Part 1–4).
3. Siapkan *ambient room-tone* (`-22` s.d. `-26 dB`), real foley SFX (`earshot` / `openverse-media-sfx` / `real-sfx`), musik dokumenter investigatif gelap (`-22 dB`), dan potong musik+ambien mati total pada tepat **5 Mandatory Silence Drops (`0.6s–0.8s`)**. Master audio `-14.0 LUFS`, True Peak `<= -1.0 dBFS`, `48 kHz` stereo.

====================================================================
FASE 4 — KEY ART, RENDER 5 VIDEO FINAL (CPU-SAFE) & QA FRAME-BY-FRAME
====================================================================
1. Jalankan `04_PORTABLE_PYTHON_TOOLS/build_key_art_and_4_endcards.py` untuk membuat:
   - `thumbs/T1_EP[XX]_FINAL.png` (`1920×1080`, teks 2–4 kata di negative space, 0% overlap wajah) + `T1_EP[XX]_B_CLEAN_NOTEXT.png`.
   - `thumbs/SHORTS_EP[XX]_ENDCARD_P1..P4.png` (`1080×1920`, `WAIT FOR PART 2/3/4 (FINALE)` / `FULL CASE COMPLETE` + `WATCH THE FULL VIDEO ON YOUTUBE · LINK IN BIO`).
   - Cek visual langsung semua file thumbnail & end-card!
2. Render **5 Video Final** secara CPU-safe headless (`ffmpeg -threads 4`, `H.264 -tune animation -crf 18 -preset medium`, `yuv420p`, `+faststart`, downscale tajam `cv2.INTER_AREA` dari `2752×1536` + kamera **Surge-and-Hold**, **MATIKAN Ken Burns linear konstan!**):
   - **Video 1 — Full 16:9 (`1920×1080 @ 30fps`, `~10:00`)**: **ZERO burned-in subtitles**, hanya **7 minimalist editorial overlays** (`0%` AI-slop pill/glow/`CCTV REC`), embed cover `T1_EP[XX]_FINAL.png`, sertakan file `.srt` terpisah untuk YouTube CC.
   - **Video 2–5 — 4 Sequential Shorts 9:16 (`1080×1920 @ 30fps`, `40–42s`, `Part 1/4` s.d. `Part 4/4 FINALE`)**: **WITH clean burned-in editorial subtitles** (`y = 66%–74%`, putih gading `#F4F1EA` + soft dark outline, 1–2 baris pendek, ZERO pill warna AI-slop) + **4 file `.srt` terpisah** + `3.5–4.0s` akhir memakai End-Card pasangannya (`P1..P4`).
3. Jalankan **Pre-Completion Frame-by-Frame Contact Sheet QA** pada seluruh **5 video** (`0` freeze, `0` glitch, `0` teks terpotong, audio sinkron).
4. Setelah 100% lulus QA, laporkan ringkasan file output lengkap beserta **Judul, Deskripsi, dan Hashtag siap copas** untuk Video Utama 16:9 dan keempat Short Part 1–4 (YouTube Shorts & Facebook Pro Reels).

Mulai dari **Fase 1** sekarang dan jalankan terus otomatis sampai selesai!
```
