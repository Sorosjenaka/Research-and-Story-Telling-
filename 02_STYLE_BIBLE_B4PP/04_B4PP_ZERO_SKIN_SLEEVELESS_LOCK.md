# 04 — `B4++` Upgrade: Prestige EP01–EP03 Editorial Stickman, Anti-3-Arm & Zero-Skin-Tone Lock

Dokumen ini adalah pembaruan standar visual **`B4++`** paling mutakhir hasil penyempurnaan nyata dari **EP01 (Hotel New World 1986)**, **EP02 (Barings Bank 88888 1995)**, dan **EP03 (Tokyo 300 Million Yen Heist 1968)** — sekaligus mencegah regresi umum seperti **tangan 3**, **baju rompi abu-abu polos murahan**, **rambut & ekspresi datar**, dan **siluet manusia realistis di latar belakang**.

---

## 1. Perbedaan Kunci: Kenapa EP01–EP03 Terlihat Mahal vs Hasil AI Biasa

| Elemen | Standar Prestige `B4++` (EP01–EP03 — WAJIB) | Kesalahan Fatal yang Bikin Hasil Terlihat Murahan / Cacat |
| :--- | :--- | :--- |
| **Kepala & Ekspresi** | Lingkaran kapur putih mulus **`#F2EFE9`** (ZERO telinga, ZERO hidung, ZERO dagu manusia) + **alis tajam penuh emosi, kantung mata/kerutan halus saat tegang, & mulut kartun ekspresif jelas** (terkejut, cemas, sinis, panik, lelah — NEVER datar/kaku). | Kepala miring samping (*side profile*) yang memicu telinga/hidung, atau ekspresi satu garis lurus membosankan. |
| **Gaya Rambut** | **Rambut era-autentik bertekstur & berlapis tinta** (belah pinggir rapi, bob retro 1968/1995, rambut beruban bergelombang, poni berantakan berkeringat saat panik, kacamata bingkai tipis retro) — **BUKAN** gumpalan hitam polos! | Gumpalan rambut hitam datar tanpa helaian/tekstur. |
| **Baju & Aksesoris (`PRESTIGE SLEEVELESS WARDROBE`)** | **WAJIB berdetail kaya era-autentik**: rompi jas/waistcoat ramping TANPA LENGAN di atas **kerah kemeja putih & dasi gelap/berpola**, kancing rompi, kantong dada, kacamata retro, kalung ID lanyard, jam tangan, atau helm patroli putih & kacamata hitam (sesuai profesi & tahun kasus). | **DILARANG KERAS** memakai rompi abu-abu polos tanpa kerah/dasi/detail ("tabung abu-abu hambar")! Tetap **TANPA lengan jas/trench tebal** agar lengan garis hitam tipis terlihat bersih. |
| **Lengan & Anti-3-Tangan (`STRICT 2-ARM LOCK`)** | **TEPAT 2 lengan garis kawat hitam tipis (`#000000`)** + **2 sarung tangan kartun putih (`#FFFFFF`)** bergaris tepi hitam (**ZERO kulit peach/tan/pink!**). Posisikan karakter di **sudut depan / 3/4 terbuka** dan sebutkan eksplisit tugas **tangan kiri** & **tangan kanan** (1 aksi fokus per karakter!). | Memposisikan karakter **membelakangi kamera (`over-the-shoulder`)** sambil menyentuh 2 benda di sisi berbeda (mis. monitor kiri + bundel uang kanan) -> Nano Banana 2.1 hampir **SELALU memunculkan tangan ke-3**! |
| **Konsistensi Seluruh Orang & Siluet** | **SETIAP orang di frame** — termasuk tokoh latar, pejalan kaki jauh, **DAN siluet gelap di pintu/jendela** — WAJIB berkepala bulat & bertubuh stickman ramping! | Munculnya siluet manusia realistis berbahu lebar di pintu/jendela/jalan belakang yang langsung merusak dunia stickman. |
| **Tinta, Material & Pencahayaan** | Garis tinta *tapered ligne-claire* `#121418` + sapuan cat *gouache* bertekstur + *fine 35mm grain* + pencahayaan praktis 3-plane (*rim light* amber/hijau CRT/merah flare di tepi kepala `#F2EFE9` + *contact shadow* gelap di lantai/meja). | Bidang vektor polos datar ala animasi Flash murah tanpa tekstur cat, tanpa *rim light*, dan tanpa kedalaman 3 bidang. |

---

## 2. Master Blok Prompt `B4++` Prestige (Copy-Paste — Teruji EP01–EP03)

### A. Prefix Gaya Novel Grafis (`B4PP_STYLE_PREFIX`)
```text
prestige 2D hand-drawn graphic-novel documentary illustration, refined modern ligne-claire ink and gouache finish, tapered organic dark-charcoal ink contours (#121418) heavier in foreground and lighter slate-tinted linework in background, rich textured matte paint fields with subtle architectural weathering, painterly rim-lighting, and fine 35mm editorial paper grain, full-bleed borderless 16:9 composition.
```

### B. Kunci Karakter Prestige & Anti-3-Tangan (`B4PP_PRESTIGE_STICKMAN_LOCK`)
```text
STRICT B4++ PRESTIGE ZERO-SKIN-TONE STICKMAN LOCK (EP01-EP03 STANDARD): strictly ZERO peach, ZERO tan, ZERO pink skin tones ANYWHERE! EVERY SINGLE person in frame — foreground, midground, distant background, AND doorway/window silhouettes — MUST be an unmistakable 2D cartoon stick-figure upgraded with rich era-authentic hair, expressive faces & tailored sleeveless clothing (strictly ZERO realistic human silhouettes with broad human shoulders anywhere!): perfectly smooth circular CHALK-WHITE (#F2EFE9) ball-head (smooth round ping-pong ball edges with strictly ZERO human ears, ZERO noses, ZERO jawlines) topped with detailed hand-inked textured era-authentic hairstyle with visible hair strands/parting (NEVER flat plain black blobs, NEVER bald spheres), crisp dark-ink eyes with vivid expressive furrowed/raised eyebrows, subtle tension lines, and clearly drawn expressive cartoon mouth matching scene emotion, wearing a rich tailored narrow SLEEVELESS era-authentic waistcoat/suit-vest over a crisp white collar & dark patterned tie (with subtle lapels, buttons, retro eyeglasses, ID lanyard, or occupational gear — NEVER a bland plain gray sleeveless tube, AND strictly ZERO thick coat/jacket/trench sleeves covering the arms!), from which STRICTLY TWO (2) thin single-stroke PURE INK-BLACK (#000000) wire stick arms attach directly to the torso sides and terminate in bright CHALK-WHITE (#FFFFFF) 4-fingered cartoon gloves outlined in black (NEVER 3 arms, NEVER floating hands, NEVER bare peach hands!), and strictly TWO thin pure-black wire stick legs ending in small shoes, with 1-step cool cel shadow, glowing environmental rim light on head/gloves, and dark grounded contact shadows.
```

### C. Aturan Blocking Pose Wajib Anti-3-Tangan (Pasang di Setiap Deskripsi Karakter!)
Jangan pernah menulis pose ambigu! Selalu tulis posisi kedua tangan secara eksplisit dan hindari pose membelakangi kamera untuk aksi kompleks:
- **BENAR**: `facing open 3/4-front view beside the glowing CRT terminal; his left white-gloved stick hand rests flat on the wooden desk edge while his right white-gloved stick hand grips a single banded cash bundle at chest height (strictly 2 arms total, 1 clear gesture).`
- **SALAH (MEMICU 3 TANGAN!)**: `seen from behind looking over shoulder at CRT monitor on the left while holding cash bundle with both hands toward the doorway on the right.`

### D. Kunci Adegan Tanpa Orang (`B4PP_EMPTY_SCENE_LOCK`)
```text
completely uninhabited empty architectural/street/still-life composition, strictly ZERO people, ZERO human figures, ZERO silhouettes, ZERO stickmen, ZERO hands anywhere in frame. purely visual unlettered storytelling, completely blank unlabelled surfaces, ZERO shop signs, ZERO dates, ZERO numbers, ZERO letters, ZERO gibberish pseudowords.
```

### E. Kunci Close-Up Tangan (`B4PP_HAND_MACRO_LOCK`)
```text
STRICT ZERO-SKIN-TONE CARTOON STICKMAN HAND DETAIL: strictly ONE single bright CHALK-WHITE (#FFFFFF) 4-fingered cartoon glove outlined in black attached to ONE thin single-stroke pure ink-black (#000000) stick forearm entering cleanly from the lower edge (ZERO peach/flesh skin hand, ZERO coat sleeve, ZERO extra hands!), dramatic rim-light & subtle cool cel shadow.
```

---

## 3. Tabel Diagnosis Cepat Defect & Perbaikan Instan

| Defect yang Terlihat di QC | Penyebab Utama | Perbaikan Wajib di Repair Batch |
| :--- | :--- | :--- |
| **Tangan 3 / Tangan ekstra mencuat dari dada** | Pose membelakangi kamera (`OTS`) + 2 objek berbeda kiri-kanan | Ubah ke **`open 3/4 front view`**, kurangi ke **1 objek utama**, tulis eksplisit tugas **`left stick hand`** & **`right stick hand` (`strictly 2 arms total`)**. |
| **Baju cuma rompi abu-abu polos hambar** | Prompt tidak mendeskripsikan detail kerah, dasi, kancing, kacamata, & warna rompi era | Wajib tambahkan: **`tailored sleeveless navy/charcoal/teal waistcoat over crisp white collar, silk tie, vest pockets, retro glasses / lanyard`** (sesuai tahun & profesi!). |
| **Rambut seperti helm hitam datar & ekspresi kaku** | Tidak mendeskripsikan helaian rambut & emosi spesifik | Sebutkan tekstur & emosi nyata: **`textured swept 1995 hair with loose strands, wide alarmed eyes, steeply furrowed eyebrows, tense open shouting/gasping mouth`**. |
| **Siluet manusia normal di pintu/latar** | Lupa mengunci figur latar sebagai stickman | Tambahkan: **`doorway silhouette MUST also be a round-headed slender stickman figure (or keep doorway 100% empty with ZERO figures)`**. |
| **Lengan jas tebal / lubang bahu putih** | Memakai kata `"trench"`, `"coat"`, `"jacket"`, `"sweater"` | Ganti dengan **`tailored narrow sleeveless waistcoat/vest ONLY (ZERO coat sleeves, ZERO fabric folds on upper arms, ZERO white oval armhole cutouts)`**. |
| **Telinga/hidung manusia muncul** | Sudut profil samping terlalu tajam | Ubah ke **`front / open 3/4 view`** + **`smooth circular ping-pong ball side edges with ZERO ears, ZERO noses`**. |
| **Teks acak di peta/toko/kalender** | Menyebut toko/kalender tanpa kunci unlettered | Ganti: **`plain blank minimalist geometric building facades with ZERO signage`** / **`blank ruled grid with red X marks only, ZERO numerals`**. |
