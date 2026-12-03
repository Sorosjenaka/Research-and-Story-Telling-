# 00 — MASTER AGENT PLAYBOOK (`B4++` Investigative Documentary System)

Dokumen ini adalah **Single Source of Truth** untuk seluruh alur kerja riset, penulisan narasi, generasi aset Google Flow `2K`, QA visual, hingga serah terima produksi video. AI Agent mana pun wajib mematuhi seluruh aturan keras di bawah ini.

---

## 1. Identitas Kanal & Format Konten Terkunci

- **Target Pasar**: Penonton dewasa berbahasa Inggris (US / Global) penyuka dokumenter investigasi nyata (*Lemmino / Fern / ColdFusion / Vox*).
- **Niche Utama**: Kasus nyata Asia & Global yang dramatis, cerdas, bernilai sejarah/teknik/finansial/kriminal non-gore, dan masih jarang dibedah kreator Barat.
- **Keamanan Monetisasi (Wajib 100%)**:
  - Bebas darah/gore eksplisit, bebas bunuh diri eksplisit, bebas korban anak di bawah umur, bebas klaim konspirasi tanpa bukti.
  - Seluruh fakta, tanggal, angka, nama lembaga, dan kronologi wajib diverifikasi lewat web search dan dicatat di `01_FACT_DOSSIER.md` sebelum menulis 1 baris naskah pun.
- **Paket Output per Episode (TOTAL 5 VIDEO + 5 FILE `.SRT`)**:
  1. **1 Video Utama Full 16:9 (`1920×1080 @ 30fps`, `~9:30–10:15`)**:
     - **ZERO burned-in subtitles** di dalam video 16:9 (100% bersih sinematik seperti *graphic novel*).
     - **WAJIB ekspor `.srt` eksternal** (`_captions.srt`) yang 100% akurat untuk fitur YouTube CC.
     - **Hanya 7 Editorial Archival Overlays super tipis** sepanjang video (**ZERO AI slop**: no kotak/pill warna-warni, no `CCTV REC` berkedip norak, no neon glow, no chapter card hitam generik).
  2. **4 Video Vertical 9:16 Berurutan (`1080×1920 @ 30fps`, `40–42 detik` per Part — `Part 1/4` s.d. `Part 4/4 TAMAT`)** untuk distribusi ganda **YouTube Shorts + Facebook Pro Reels**:
     - Dirancang sebagai seri bersambung (`Part 1` -> `Part 2` -> `Part 3` -> `Part 4 Finale`), bukan potongan duplikat acak, sehingga **100% aman dari indikasi spam** di YouTube Shorts maupun FB Pro.
     - **WAJIB pakai burned-in editorial subtitles bersih** di zona aman `y = 66%–74%` (putih gading `#F4F1EA` + soft dark outline, 1–2 baris pendek, ZERO kotak/pill warna norak) + **4 file `.srt` terpisah**.
     - `3.5–4.0 detik` terakhir tiap Part WAJIB menampilkan End-Card pasangannya (`SHORTS_EPXX_ENDCARD_P1..P4.png`):
       - Part 1: **`WAIT FOR PART 2`** + bawahnya **`WATCH THE FULL VIDEO ON YOUTUBE · LINK IN BIO`**
       - Part 2: **`WAIT FOR PART 3`** + bawahnya **`WATCH THE FULL VIDEO ON YOUTUBE · LINK IN BIO`**
       - Part 3: **`WAIT FOR PART 4 (FINALE)`** + bawahnya **`WATCH THE FULL VIDEO ON YOUTUBE · LINK IN BIO`**
       - Part 4: **`FULL CASE COMPLETE`** + bawahnya **`WATCH THE FULL VIDEO ON YOUTUBE · LINK IN BIO`**
     - Dilengkapi `SHORTS_UPLOAD_PACK_EPXX.md` berisi **Judul, Deskripsi (dengan CTA *Wait for Part X* + link bio YouTube), dan 6 Hashtag tertarget** siap copy-paste per Part!

---

## 2. Batas Peran (Strict Role Boundary)

Untuk menjaga fokus kualitas:
1. **Peran A — Research, Script & Asset Pack Agent**:
   - Menjalankan riset topik, verifikasi fakta (`01_FACT_DOSSIER.md`), penulisan `MASTER_SCRIPT.md` + `dialog_epXX.csv` + `titles_epXX.txt` + `SHORTS_UPLOAD_PACK_EPXX.md`, audit Virality (`>= 85/100`) & `DESLOP`, pembuatan `prompts_epXX.json`, generasi & QA `56+` aset `2K` di Google Flow, perakitan Hero Thumbnail (`T1_EPXX_FINAL.png`, `T1_EPXX_B_CLEAN_NOTEXT.png`) + 4 End-Card (`P1..P4`), laporan `QA_EPXX.md`, dan `PROMPT_PRODUKSI_VIDEO_EPXX.md`.
   - **TIDAK** merender `.mp4` atau men-generate TTS audio (kecuali diperintahkan eksplisit).
2. **Peran B — Video Production Agent (`Bot Video Animasi` / `Bot Video Motions`)**:
   - Menerima `PROMPT_PRODUKSI_VIDEO_EPXX.md` + seluruh aset `2K` yang sudah lulus QA.
   - Mengeksekusi voiceover (`Brian` / `Orus`, `158–165 WPM`), SFX nyata + 5 *Silence Drops*, kamera 2.5D *Surge-and-Hold* (NO linear Ken Burns!), compositing `1920×1080` + 4 Shorts `1080×1920`, render CPU-safe (`ffmpeg -threads 4`, `-14.0 LUFS`), dan contact-sheet QA frame-by-frame.

---

## 3. Alur Produksi 7 Tahap (End-to-End Pipeline)

1. **Tahap 1 — Pemilihan Topik & Verifikasi Fakta (`01_FACT_DOSSIER.md`)**:
   - Riset web untuk memverifikasi tanggal, jam, lokasi, angka uang (nilai asli + inflasi saat ini), jumlah orang, mekanisme teknis, dan *aftermath* dunia nyata.
   - Rincian ada di [`01_RESEARCH_AND_VIRALITY_SYSTEM/01_TOPIC_RESEARCH_AND_FACT_DOSSIER.md`](./01_RESEARCH_AND_VIRALITY_SYSTEM/01_TOPIC_RESEARCH_AND_FACT_DOSSIER.md).
2. **Tahap 2 — Penulisan Naskah `MASTER_SCRIPT.md` + `dialog_epXX.csv` + `4-Part Shorts`**:
   - Bangun 5–6 Babak (`~56` shot, `1,550–1,700` kata -> `~9:45–10:15` pada `160–165 WPM`).
   - Terapkan **4-Pillar Storytelling** (*Story Ladder >= L4*, *Attention Trap* + *Head Fake*, *Retention by Action*, *Illusion of Novelty*), **5 Mandatory Silence Drops (`0.6s–0.8s`)**, **7 Editorial Overlays**, dan **DESLOP Filter** (0 em-dash `—`, 0 klise AI).
   - Wajib lulus **Audit 6 Dimensi (`>= 85/100`, setiap dimensi `>= 80`)** — jika `< 85`, wajib *auto-reject & rewrite*.
3. **Tahap 3 — Penyusunan Prompt `B4++` (`prompts_epXX.json`) & Batch Google Flow**:
   - Gunakan **Kunci Anatomi `B4++ Zero-Skin-Tone Pure Stickman`** (lihat [`02_STYLE_BIBLE_B4PP/04_B4PP_ZERO_SKIN_SLEEVELESS_LOCK.md`](./02_STYLE_BIBLE_B4PP/04_B4PP_ZERO_SKIN_SLEEVELESS_LOCK.md)).
   - Kelompokkan `9` prompt per batch untuk `Agen Flow` (`Gambar · 16:9 · Nano Banana 2.1 · x1`).
4. **Tahap 4 — Generasi Google Flow & Pre-Download Pixel QC (STOP GATE)**:
   - Submit batch -> tunggu seluruh kartu selesai di grid -> **BERHENTI SEBELUM DOWNLOAD**.
   - Ambil screenshot grid bersih -> audit setiap kartu (lengan ekstra? lengan jas tebal? kulit peach? telinga/hidung manusia? teks acak?).
   - **SKIP** kartu yang gagal! Unduh **HANYA** kartu yang lulus, wajib pilih **`2K` (`2K Resolusi ditingkatkan`, `2752×1536`, `>= 2500 px` lebar — DILARANG `1K`!)** dengan jeda **`6–8 detik`** antar klik agar tidak kena `PUBLIC_ERROR_UNUSUAL_ACTIVITY`.
5. **Tahap 5 — Repair Micro-Batch & Full-Res `2K` Forensic Audit**:
   - Regenerasi hanya shot yang gagal dengan perbaikan prompt presisi.
   - Setelah seluruh `56/56 + T1_RAW` tersimpan di disk, jalankan `verify_2k_shots_and_qc_sheets.py` (cek dimensi `>= 2500px`, cek keunikan `SHA256`, buat contact sheet `1920×1800`) dan lakukan **Full-Res `2K` Audit** secara menyeluruh hingga **`0` cacat tersisa**.
6. **Tahap 6 — Perakitan Key Art & 4-Part End-Cards**:
   - Jalankan `build_key_art_and_4_endcards.py` untuk menghasilkan:
     - `T1_EPXX_FINAL.png` (`1920×1080`, teks `2–4` kata di *negative space*, 0% menimpa wajah/subjek)
     - `T1_EPXX_B_CLEAN_NOTEXT.png` (`1920×1080`, varian A/B tanpa teks)
     - `SHORTS_EPXX_ENDCARD_P1.png` s.d. `P4.png` (`1080×1920`)
   - Inspeksi visual langsung seluruh thumbnail & end-card sebelum disetujui.
7. **Tahap 7 — Paket Handoff (`QA_EPXX.md`, `PROMPT_PRODUKSI_VIDEO_EPXX.md`, `SHORTS_UPLOAD_PACK_EPXX.md`)**:
   - Finalisasi prompt siap copas untuk `Bot Video Animasi` / `Bot Video Motions` dan serahkan bersama paket upload YT Shorts & FB Pro Reels.

---

## 4. Ringkasan 8 Aturan Non-Negotiable (Jangan Pernah Dilanggar)

1. **ZERO Skin Tone**: Tidak ada warna kulit *peach/tan/pink* di wajah, leher, atau tangan siapa pun — kepala wajib `#F2EFE9` bulat mulus + tangan wajib sarung tangan kartun putih `#FFFFFF`.
2. **SLEEVELESS Lock**: Semua karakter wajib memakai rompi/vest tanpa lengan (`solid dark sleeveless vest`, HINDARI kata `"trench"` / `"sweater"` / `"coat"` / `"white shirt underneath"` yang memicu lengan kain atau lubang bahu putih!) agar tepat **2 lengan garis hitam tipis `#000000`** terlihat bersih dari bahu ke sarung tangan.
3. **ZERO Human Ears / Noses / Jawlines**: Kepala stickman harus bulat mulus seperti bola ping-pong berambut era-autentik (tanpa garis telinga, tanpa hidung, tanpa dagu tajam).
4. **ZERO Text / Numbers inside Flow Images**: Semua permukaan kertas, kalender, poster buronan, toko di peta, dan layar wajib 100% tanpa huruf/angka agar tidak muncul teks acak AI.
5. **100% Native `2K` Google Flow (`>= 2500 px`)**: Dilarang keras downgrade diam-diam ke `1K`.
6. **ZERO Burned-In Subtitles di Video 16:9 Utama** (wajib `.srt` terpisah), dan **WAJIB Clean Burned-In Subtitles di 4 Short 9:16** (+ 4 `.srt` terpisah).
7. **ZERO AI Slop di Teks & Narasi**: Bebas em-dash (`—`), bebas *"Not X, it's Y"*, bebas kotak pill warna-warni, bebas `CCTV REC` berkedip norak.
8. **NO Linear Ken Burns**: Kamera video memakai *Surge-and-Hold* (`55%` Calm Hold, `18%` Snap Punch-In `0.22–0.38s` lalu hold, `12%` Scale Pull-Out, `15%` Precision Pan).
