# 04 — `B4++` Upgrade: Zero-Skin-Tone Pure Stickman & Anti-Artifact Production Lock

Dokumen ini adalah pembaruan produksi paling mutakhir (`B4++`) hasil penyempurnaan nyata dari produksi **EP01 (Hotel New World 1986)**, **EP02 (Barings Bank 88888 1995)**, dan **EP03 (Tokyo 300 Million Yen Heist 1968 — `57/57` lulus Full-Res `2K` Audit)**.

---

## 1. Perbedaan Kunci `B4+` -> `B4++`

Pada `B4+` awal, stickman masih berkepala botak polos tanpa rambut dan kadang tanpa mulut, serta rentan memunculkan warna kulit *peach*, lengan jas tebal, atau telinga manusia pada Nano Banana 2.1. **`B4++`** mengunci solusi permanennya:

| Aspek | Standar `B4++` Terkunci (NON-NEGOTIABLE) | Penyebab Gagal yang Harus Dihindari |
| :--- | :--- | :--- |
| **Kepala** | Lingkaran bulat mulus kapur putih **`#F2EFE9`** seperti bola ping-pong (**ZERO telinga manusia, ZERO hidung, ZERO garis rahang/dagu tajam**). | Hindari sudut *side-profile* tajam (`side-3/4` sempit) yang sering memicu hidung/telinga — prioritaskan **`front / 3-quarter front view`**. |
| **Rambut** | **WAJIB berambut era-autentik** (mis. belah pinggir 1968, bob retro, rambut beruban detektif, helm polisi dengan poni terlihat di pelipis) — **NEVER bald spheres**. | Kepala botak tanpa rambut membuat karakter sulit dibedakan antar-tokoh. |
| **Ekspresi Wajah** | Mata titik tinta gelap tegas + alis ekspresif + **mulut kartun sederhana yang jelas sesuai emosi** (NEVER mouthless). | Ekspresi datar/tanpa mulut mengurangi daya tarik emosional dokumenter. |
| **Tubuh & Lengan (`SLEEVELESS LOCK`)** | Torso berpakaian ramping **TANPA LENGAN** (`solid dark sleeveless vest / tank-vest`), dengan **TEPAT DUA (`2`) lengan garis kawat hitam pekat tipis (`#000000`)** langsung menyambung dari sisi torso! | **JANGAN PERNAH** menulis kata `"trench coat"`, `"jacket"`, `"sweater"`, atau `"white shirt underneath"` untuk detektif/pegawai — kata-kata itu memicu lengan jas kain tebal atau lubang bahu oval putih! |
| **Tangan & Warna Kulit (`ZERO-SKIN-TONE`)** | Kedua lengan kawat hitam berakhir pada **sarung tangan kartun putih kapur (`#FFFFFF`)** bergaris tepi hitam. **STRICTLY ZERO PEACH / TAN / PINK SKIN TONES ANYWHERE!** | Tangan polos warna kulit merusak identitas stickman dan memicu *uncanny valley*. |
| **Kaki** | Tepat **2 kaki kawat hitam tipis (`#000000`)** bercabang jelas dari pinggul + sepatu/bot kecil sederhana + *grounded contact shadow*. | Kaki menyatu atau melayang tanpa bayangan lantai. |
| **Teks & Angka di Gambar** | **100% UNLETTERED**: seluruh papan toko, kalender, poster buronan, ikon peta, layar CRT, dan berkas wajib polos/coretan abstrak tanpa huruf atau angka! | AI hampir selalu menghasilkan huruf acak (*gibberish* seperti `OGMNER`, angka kalender rusak) bila diminta menggambar tanda toko atau tanggal. |

---

## 2. 4 Blok Prompt Copy-Paste `B4++` (Terbukti Lolos Audit 56/56 `2K`)

### A. Prefix Gaya Inti (`B4PP_STYLE_PREFIX`)
```text
prestige 2D hand-drawn graphic-novel documentary illustration, refined modern ligne-claire ink and gouache finish, tapered organic dark-charcoal ink contours (#121418) heavier in foreground and lighter slate-tinted linework in background, rich textured matte paint fields with subtle weathering and fine 35mm editorial paper grain, full-bleed borderless 16:9 composition.
```

### B. Kunci Karakter (`B4PP_STICKMAN_LOCK` — Untuk Semua Shot Berkarakter)
```text
STRICT ZERO-SKIN-TONE SLEEVELESS PURE STICKMAN LOCK: strictly ZERO peach, ZERO tan, ZERO pink skin tones ANYWHERE in the entire image! EVERY SINGLE character foreground AND background is an unmistakable classic 2D cartoon stick-figure upgraded with era-authentic hair & solid sleeveless clothing: perfectly smooth flat circular CHALK-WHITE (#F2EFE9) round ball-head like a ping-pong ball (smooth circular side edges with strictly ZERO human ears, ZERO human noses, ZERO jawlines/chins) ALWAYS topped with distinct hand-drawn textured era-authentic hairstyle (NEVER bald smooth spheres), crisp dark-ink dot eyes with readable expressive eyebrows AND clearly drawn simple cartoon mouth matching emotion (NEVER mouthless), compact narrow SOLID SLEEVELESS vest torso ONLY (strictly ZERO coats, ZERO jackets, ZERO sweaters, ZERO sleeves covering upper arms, ZERO white shoulder holes) from which strictly TWO (2) bare thin single-stroke PURE INK-BLACK (#000000) stick-figure wire arms attach directly to the dark torso sides and terminate in bright CHALK-WHITE (#FFFFFF) 4-fingered cartoon gloves outlined in black (NEVER flesh/peach bare hands, NEVER 3 arms!), and two thin single-stroke pure ink-black (#000000) wire stick legs ending in small shoes, subtle 1-step cool cel shadow and dark grounded contact shadows.
```

### C. Kunci Adegan Tanpa Orang (`B4PP_EMPTY_SCENE_LOCK` — Arsitektur / Bukti / Peta / Diagram)
```text
completely uninhabited empty architectural/street/still-life composition, strictly ZERO people, ZERO human figures, ZERO stickmen, ZERO hands anywhere in frame. purely visual unlettered storytelling, completely blank unlabelled surfaces, ZERO shop signs, ZERO dates, ZERO numbers, ZERO letters, ZERO gibberish pseudowords.
```

### D. Kunci Close-Up Tangan (`B4PP_HAND_MACRO_LOCK` — `CAM-06` / `CAM-10` Bukti Fisik)
```text
STRICT ZERO-SKIN-TONE CARTOON STICKMAN HAND DETAIL: strictly ONE single bright CHALK-WHITE (#FFFFFF) 4-fingered cartoon glove outlined in black attached to ONE thin single-stroke pure ink-black (#000000) stick forearm entering cleanly from the lower edge (ZERO peach/flesh skin hand, ZERO coat sleeve, ZERO extra hands!), subtle cool cel shadow.
```

### E. Suffix Bersih (`B4PP_CLEAN_SUFFIX`)
```text
strict 3-plane atmospheric depth. pure 2D matte editorial finish, borderless full-bleed 16:9 frame (ZERO vignette hoops or dark borders), purely visual unlettered storytelling, blank unlabeled surfaces with ZERO readable text, ZERO letters, ZERO numbers, ZERO watermarks.
```

---

## 3. Jebakan Umum Nano Banana 2.1 & Cara Memperbaikinya (Pelajaran Nyata EP02 & EP03)

| Gejala Defect di Flow | Akar Masalah di Prompt | Fix Pasti Berhasil |
| :--- | :--- | :--- |
| Detektif memakai jas hujan berlengan tebal | Menulis `"trench-vest"` atau `"jacket vest"` | Hapus kata `trench`/`jacket`/`coat`/`sweater`! Ganti: **`solid charcoal SLEEVELESS simple tank-vest torso ONLY (zero sleeves, zero fabric folds on arms)`**. |
| Lubang oval putih aneh di bahu rompi | Menulis `"vest over white collared shirt"` | Pakai **`solid dark sleeveless high-neck vest (NO white shirt underneath, NO white shoulder armhole cutouts)`**. |
| Telinga/hidung manusia muncul di kepala bulat | Sudut `side-3/4` atau terlalu banyak karakter rapat | Ubah sudut ke **`front-facing / open 3-quarter front view`** + tulis eksplisit **`smooth circular ping-pong ball side edges with ZERO ear bumps, ZERO noses`**. |
| Huruf acak di peta/toko kecil/kalender | Menyebut `"hardware shops"`, `"tear-off calendar"` | Ganti: **`plain blank minimalist geometric building silhouettes with blank facades and ZERO signage boards`** / **`blank white ruled grid squares with hand-drawn red X marks only, ZERO numerals`**. |
| Diagram timeline malah menggambar truk/gedung | Memakai kata `"architectural"` atau `"industrial"` | Tulis di awal: **`pure flat 2D editorial infographic timeline diagram on dark midnight-slate drafting sheet — strictly ZERO trucks, ZERO buildings, ZERO people`** + sebut jumlah elemen pasti (`strictly SEVEN (7) vertical amber bars`). |
| Muncul 3 lengan atau tangan melayang | Meminta karakter memegang 2 benda sekaligus di sudut sempit | Batasi **1 objek utama per karakter**, sebutkan posisi kedua tangan secara eksplisit (`left hand resting on hip, right hand holding flashlight`). |
