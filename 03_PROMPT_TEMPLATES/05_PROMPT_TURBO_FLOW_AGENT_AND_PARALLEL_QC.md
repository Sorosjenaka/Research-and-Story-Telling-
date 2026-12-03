# Prompt Template 05 — TURBO Google Flow Batch-9 + Instant Parallel Sub-Agent QC (40 Menit, Anti-Lemot 5 Jam!)

Gunakan protokol ini setiap kali menjalankan generasi gambar Google Flow `2K` agar AI Agent menyelesaikan **56/56 + Thumbnail dalam ~35–45 menit** (BUKAN 5 jam bolak-balik edit satu per satu!).

---

## 1. Kenapa Agent Bisa Lemot Sampai 5 Jam (WAJIB HINDARI!)
1. **DILARANG KERAS klik masuk ke modal edit 1 gambar (`"Apa yang ingin Anda ubah?"`) satu per satu!** Mengedit gambar di modal satuan membuang puluhan giliran browser dan sering mengulang bug yang sama.
2. **DILARANG generate 1 prompt per submit!** Selalu pakai **Agen Flow = ON** di halaman **Grid Proyek (`https://flow.google.com/project/...`)** dan kirim **9 prompt sekaligus dalam 1 pesan tunggal** (`Gambar · 16:9 · Nano Banana 2.1 · x1`).
3. **DILARANG download dulu baru cek!** Semua QC dilakukan di **Grid Proyek** sebelum mengklik `Unduh -> 2K` sehingga tidak buang waktu mendownload gambar cacat.

---

## 2. Alur Kerja TURBO 5 Langkah (Per Batch = ~5 Menit)

1. **Submit Batch-9 (`Agen Flow ON`, Grid Proyek)**:
   - Pastikan preset = **`Gambar · 16:9 · Nano Banana 2.1 · x1`** dan **`Agen Flow = ON`**.
   - Kirim **9 prompt sekaligus** (`Batch 1 = S001–S009`, `Batch 2 = S010–S018`, ..., `Batch 6 = S046–S056 + T1_RAW`) dalam 1 pesan tunggal dari file `.txt` yang sudah memakai `B4PP_PRESTIGE_STICKMAN_LOCK` (`02_STYLE_BIBLE_B4PP/04_B4PP_ZERO_SKIN_SLEEVELESS_LOCK.md`).
2. **Tunggu 100% Selesai di Grid -> Ambil 1 Screenshot Grid Bersih**:
   - Begitu seluruh `9/9` kartu selesai ter-render di grid atas (tidak ada loading spinner), **tutup panel samping**, pastikan tidak ada hover menu, dan ambil **1 screenshot grid penuh** (`1280×1800` atau `1024×1400`) yang menampilkan ke-9 kartu sekaligus (`index 0..8`) beserta pemetaan judul kartunya.
   - **STOP BEFORE DOWNLOADING!**
3. **Auto-Crop 9 Kartu + Langsung Panggil Sub-Agent QC Paralel (1 Giliran = Semua 9 Kartu Selesai Di-QC!)**:
   - Jalankan skrip Python singkat (2 detik) untuk memotong screenshot grid menjadi 9 file crop 2× zoom (`card_0.png`..`card_8.png`).
   - **LANGSUNG panggil 1–2 Sub-Agent QC secara paralel** (mis. Auditor A cek `card_0..4`, Auditor B cek `card_5..8`) untuk menginspeksi seluruh kartu serentak berdasarkan 6 syarat keras:
     1. Tepat **2 lengan + 2 kaki** (nol tangan 3, nol tangan melayang)?
     2. **0% kulit peach/tan/pink** (kepala `#F2EFE9` + sarung tangan putih `#FFFFFF`)?
     3. **Prestige Wardrobe** (rompi berkerah & dasi/aksesoris era, rambut bertekstur, ekspresi tajam — BUKAN rompi abu-abu polos hambar, BUKAN lengan jas tebal)?
     4. **0 telinga/hidung manusia** & **0 siluet manusia realistis** di latar/pintu?
     5. **0 teks/angka acak** di peta/kalender/toko/layar?
     6. **Sesuai brief adegan & kontinuitas cerita**?
   - Sub-Agent QC WAJIB langsung mengembalikan **Tabel Sortir Instan**:
     - `PASS -> DOWNLOAD 2K SEKARANG`: `[index ...]`
     - `FAIL -> SKIP & MASUK DAFTAR REPAIR`: `[index ... + alasan spesifik + fix prompt]`
4. **Batch `2K` Download (HANYA Kartu PASS) + Lanjut Batch Berikutnya Seketika**:
   - Operator browser **SKIP seluruh index FAIL**.
   - Unduh semua index **PASS** secara berurutan di **`2K` (`2K Resolusi ditingkatkan`, `2752×1536`, jeda `6–8 detik` antar klik)** dalam 1 rangkaian kerja, verifikasi file `> 1 MB` di folder download, lalu **LANGSUNG submit Batch 9 berikutnya**!
5. **1 Repair Batch Gabungan + 1 Final Full-Res `2K` Parallel Audit**:
   - Kumpulkan semua shot FAIL dari Batch 1–6 (biasanya cuma `6–10` shot total) -> perbaiki akar prompt-nya -> submit sekaligus dalam **1 Repair Batch akhir** -> QC grid -> download `2K` -> jalankan `04_PORTABLE_PYTHON_TOOLS/verify_2k_shots_and_qc_sheets.py` -> audit paralel akhir pada 4 lembar `QC_SHEET_01..04.jpg` -> **SELESAI 57/57 ZERO-DEFECT!**

---

## 3. Prompt Rescue & Turbo Siap Copas untuk AI Agent (Jika Agent Mulai Lemot atau Gambar Cacat)

Salin seluruh teks di bawah ini dan langsung tempel ke AI Agent yang sedang mengerjakan Google Flow:

```text
STOP mengedit gambar satu per satu di modal detail ("Apa yang ingin Anda ubah?")! Itu alasan kenapa kerja lamban berjam-jam dan hasilnya terus cacat!

WAJIB baca ulang panduan terbaru dari repo saya:
- `https://github.com/Sorosjenaka/Research-and-Story-Telling-/blob/main/02_STYLE_BIBLE_B4PP/04_B4PP_ZERO_SKIN_SLEEVELESS_LOCK.md`
- `https://github.com/Sorosjenaka/Research-and-Story-Telling-/blob/main/03_PROMPT_TEMPLATES/05_PROMPT_TURBO_FLOW_AGENT_AND_PARALLEL_QC.md`

Terapkan 2 PERBAIKAN WAJIB ini mulai sekarang:

### 1. PERBAIKI KUALITAS VISUAL & ANATOMI KE STANDAR PRESTIGE EP01–EP03 (STOP TANGAN 3 & STOP BAJU ABU-ABU POLOS!)
- **ANTI-3-TANGAN**: DILARANG memposisikan karakter membelakangi kamera (`back-turned OTS`) sambil memegang/menunjuk 2 benda di sisi berbeda! Paksa **`open 3/4 front view`**, maksimal **1 objek/aksi fokus per karakter**, dan sebutkan eksplisit posisi **tangan kiri** dan **tangan kanan** (`strictly TWO thin pure-black wire stick arms + bright white cartoon gloves total — NEVER 3 arms!`).
- **PRESTIGE WARDROBE, RAMBUT & EKSPRESI (SEKELAS EP01–EP03)**: DILARANG rompi abu-abu polos hambar! Setiap karakter WAJIB memakai **tailored narrow SLEEVELESS era-authentic waistcoat/suit-vest over crisp white collared shirt & patterned/dark tie** (dengan kerah, kancing, kantong, kacamata retro, ID lanyard, atau atribut profesi era — TETAP tanpa lengan jas tebal!), **rambut era bertekstur helaian tinta** (BUKAN gumpalan hitam polos!), serta **alis & mulut ekspresif tajam** (cemas, syok, tegas, panik — BUKAN garis lurus kaku!).
- **ZERO HUMAN SILHOUETTE & ZERO SKIN TONE**: Kepala wajib bulat mulus `#F2EFE9` (0 telinga, 0 hidung, 0 kulit peach). SETIAP orang di latar, jendela, atau siluet pintu WAJIB juga stickman berkepala bulat (DILARANG siluet manusia berbahu lebar realistis di pintu/jalan!).
- **STYLE GRAPHIC NOVEL**: Wajib pertahankan `tapered ligne-claire charcoal ink (#121418)`, sapuan cat *gouache* bertekstur, `fine 35mm paper grain`, pencahayaan praktis 3-plane + *rim light* pada kepala & sarung tangan (BUKAN flat cartoon polos!).

### 2. PERCEPAT ALUR KERJA JADI TURBO BATCH-9 + INSTANT PARALLEL SUB-AGENT QC!
1. Kembali ke halaman **Grid Proyek Google Flow**, pastikan **Preset = `Gambar · 16:9 · Nano Banana 2.1 · x1`** dan **`Agen Flow = ON`**.
2. Kirim **9 prompt sekaligus** dalam **1 pesan tunggal** (jangan 1-per-1!).
3. Begitu **100% semua 9 kartu selesai muncul di grid**, JANGAN klik modal detail dan JANGAN download dulu! Tutup sidebar, ambil **1 screenshot penuh seluruh grid (`index 0..8`)**, lalu crop otomatis 9 kartu dengan Python.
4. **LANGSUNG spawn 2 Sub-Agent QC paralel** (Auditor A cek `index 0..4`, Auditor B cek `index 5..8`) untuk menginspeksi seluruh gambar sekaligus dan langsung menyusun daftar sortir:
   - **PASS (`DOWNLOAD 2K SEKARANG`)**: daftar index kartu bersih + mapping `SXXX`.
   - **FAIL (`SKIP — MASUK REPAIR BATCH`)**: daftar index kartu cacat (tangan 3, rompi polos, siluet manusia, telinga/hidung, lengan jas, teks acak) + revisi prompt-nya.
5. Operator browser **SKIP semua FAIL**, langsung unduh **`2K Resolusi ditingkatkan` (`2752×1536`, jeda `6–8s` antar klik, DILARANG `1K`)** hanya untuk kartu PASS dalam 1 rangkaian, lalu **LANGSUNG lanjut ke Batch 9 berikutnya**!
6. Kumpulkan semua FAIL dari seluruh batch untuk dibereskan sekaligus di **1 Repair Batch akhir**, bukan diperbaiki satuan berjam-jam!

Konfirmasikan daftar shot yang sudah tersimpan bersih (`>= 2500px`) di disk saat ini, perbaiki prompt batch yang tersisa memakai standar Prestige EP01–EP03 di atas, dan langsung eksekusi mode **Turbo Batch-9 + Parallel QC** sekarang!
```
