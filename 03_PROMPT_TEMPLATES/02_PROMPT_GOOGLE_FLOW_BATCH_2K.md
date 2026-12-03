# Prompt Template 02 — Format Batch Google Flow `2K` & Protokol QC Anti-Cacat

Gunakan format ini setiap kali men-generate gambar di **Google Flow (`flow.google.com`)** dengan **Agen Flow ON**.

---

## 1. Setting Wajib Google Flow (Cek Sebelum Submit)
- **Preset**: `Gambar · 16:9 · Nano Banana 2.1 · x1` (`1 output per prompt`, BUKAN `x2`/`x4`!)
- **Agen Flow**: **ON**
- **Ukuran Batch**: **`9` prompt per 1 pesan chat** (mis. `S001–S009`, `S010–S018`, ..., `S049–S056 + T1_EPXX_B4PP`).

---

## 2. Template Pesan Batch untuk `Agen Flow` (Copy-Paste)

```text
Generate ALL 9 separate 16:9 full-bleed borderless images below using Nano Banana 2.1 (1 image per prompt; CRITICAL PALETTE & ANATOMY RULE: ZERO peach/tan/pink skin tones anywhere! Every character foreground AND background MUST have a purely spherical chalk-white #F2EFE9 round ball-head with ZERO human ears/noses/chins, textured era-authentic hair, expressive brows & mouth, solid narrow SLEEVELESS vest torso ONLY [ZERO coats, ZERO sleeves, ZERO white shoulder holes], strictly TWO thin pure-black #000000 wire stick arms + bright white #FFFFFF cartoon gloves [NEVER 3 arms!], and 2 thin black stick legs; 100% unlettered surfaces with ZERO text/letters/numbers; zero people on empty shots):

[S001] <Prompt lengkap S001 memakai B4PP_STYLE_PREFIX + Kamera + Lokasi + B4PP_STICKMAN_LOCK / EMPTY_SCENE_LOCK + Palet + B4PP_CLEAN_SUFFIX>

[S002] <Prompt lengkap S002>
...
[S009] <Prompt lengkap S009>
```

---

## 3. STOP GATE: Pre-Download Pixel & Limb QC (WAJIB Sebelum Download!)

Begitu seluruh `9` kartu selesai ter-render di grid Google Flow:
1. **BERHENTI — JANGAN KLIK DOWNLOAD DULU!**
2. Ambil screenshot penuh grid atas (tutup panel samping jika menutupi kartu).
3. Audit **setiap kartu** terhadap 5 kriteria keras:
   - [ ] **Jumlah Lengan & Kaki**: Tepat `2` lengan + `2` kaki per stickman (nol 3 lengan, nol tangan melayang)?
   - [ ] **Zero Skin Tone**: `0%` warna kulit *peach/tan/pink* di wajah/leher/tangan?
   - [ ] **Sleeveless Lock**: `0` lengan jas/trench/sweater tebal? Lengan kawat hitam tipis bersih?
   - [ ] **Pure Ball Head**: `0` telinga manusia, `0` hidung, `0` dagu tajam, dan punya rambut era-autentik?
   - [ ] **Zero Garbled Text & Continuity**: `0` huruf/angka acak di toko/peta/kalender/kertas, serta warna properti & alur cerita sesuai naskah?
4. **SKIP kartu FAIL!** Jangan pernah di-download ke disk. Catat ID-nya untuk *Repair Batch*.
5. **Download HANYA kartu PASS secara ketat di `2K`**:
   - Klik menu `Unduh` -> pilih **`2K` (`2K Resolusi ditingkatkan`, `~2752×1536`)** — **DILARANG KERAS klik `1K Ukuran asli`!**
   - Beri **jeda `6–8 detik`** antar klik unduh `2K` agar tidak terkena rate-limit `PUBLIC_ERROR_UNUSUAL_ACTIVITY`. Jika rate-limit muncul, tunggu cooldown 30–60 detik lalu ulangi di `2K`, jangan pernah downgrade ke `1K`.

---

## 4. Full-Res `2K` Forensic Audit (Setelah `56/56 + T1` Terkumpul)

1. Jalankan skrip portabel [`04_PORTABLE_PYTHON_TOOLS/verify_2k_shots_and_qc_sheets.py`](../04_PORTABLE_PYTHON_TOOLS/verify_2k_shots_and_qc_sheets.py) untuk memastikan:
   - Seluruh `56` shot + `T1_RAW` memiliki lebar **`>= 2500 px`** (`2752×1536`).
   - Seluruh `56` file memiliki hash `SHA256` **unik** (`0` file tertukar/duplikat).
   - Terbuat 4 lembar *contact sheet* resolusi tinggi (`1920×1800`) untuk audit visual penuh.
2. Periksa seluruh 4 *contact sheet* (plus buka file `2K` asli untuk shot karakter yang kecil/meragukan).
3. Bila ditemukan cacat mikro sekecil apa pun (telinga kecil, huruf acak di ikon peta, lengan sweater pada 1 tokoh), poles ulang shot tersebut dalam *Micro Repair Batch* hingga **`57/57` (`56` shot + `T1`) = 100% PASS ZERO-DEFECT**.
