# 03 — Panduan Narasi Investigatif & Filter DESLOP (Anti-Gaya-AI)

Dokumen ini mengatur cara menulis narasi suara yang terdengar **100% manusia asli, tenang, tajam, dan sinematik** (bukan gaya baca esai AI atau YouTuber heboh).

---

## 1. Karakter Suara & Ritme Narasi (US Investigative Market)

- **Persona Suara Terkunci**: **Brian** (ElevenLabs `nPczCjzI2devNBz1zQrb`) atau **Orus** (Gemini TTS) — pria dewasa AS, tenang, kering (*dry*), berwibawa, tidak teriak, tidak berbisik horor murahan. Semakin mengerikan faktanya, semakin datar dan dingin cara mengucapkannya.
- **Kecepatan Target**: **`158–165 WPM`** (`~1,550–1,680` kata untuk video `~10:00`).
- **First-Frame Audio Gate**: Kalimat pertama WAJIB dimulai dalam `<= 0.15 detik` sejak video diputar (nol intro logo 5 detik, nol salam *"Hey guys, welcome back"*).
- **Kontras Ritme Kalimat**:
  - Padukan kalimat penjelasan yang mengalir (`12–18` kata) dengan hantaman pendek tajam (`3–6` kata): *"Nobody saw the switch."*, *"The purchase price was one pound."*, *"They never caught him."*
- **Ramah TTS (Voiceover-Safe Spelling)**:
  - Tulis angka besar dan tahun dengan ejaan alami yang nyaman diucapkan TTS (`two hundred ninety-four million yen`, `December tenth, 1975`, `one hundred seventy thousand officers`).
  - Hindari singkatan teknis ambigu di teks narasi (tulis `Tokyo Metropolitan Police`, bukan `TMPD`).
- **5 Mandatory Silence Drops (`0.6s–0.8s`)**:
  - Tandai persis 5 titik di `MASTER_SCRIPT.md` dan `dialog_epXX.csv` (`silence_drop_s`: `0.6`–`0.8`) di mana BGM & ambien **mati total** sesaat sebelum atau sesudah kalimat paling mengejutkan.

---

## 2. Filter Wajib DESLOP (Hapus 100% Pola Tulisan AI)

Jalankan pemeriksaan ini sebelum mengunci `MASTER_SCRIPT.md`, `dialog_epXX.csv`, `titles_epXX.txt`, dan `SHORTS_UPLOAD_PACK_EPXX.md`:

### A. WAJIB POTONG / TULIS ULANG
1. **NOL Em-Dash (`—`) & Double-Hyphen (`--`)**:
   - Ganti setiap `—` dengan titik (`.`) atau koma (`,`). Em-dash berulang adalah tanda paling mencolok dari tulisan AI sekaligus merusak jeda TTS/subtitle.
2. **NOL Kontras Klise AI Berulang**:
   - Dilarang menulis pola *"It wasn't just X. It was Y."* / *"Not because of X, but because of Y."* berulang kali. Langsung nyatakan **Y** secara tegas!
3. **NOL Filler / Basa-Basi Kosong**:
   - Hapus: *"Here's the thing:"*, *"Let that sink in."*, *"Think about that for a second."*, *"In this video, we will explore..."*, *"Little did they know..."*, *"It's worth noting that..."*.
4. **NOL Kosakata Klise AI**:
   - Hindari: *"delve"*, *"tapestry"*, *"quietly"*, *"unprecedented" (jangan diulang)*, *"serves as a stark reminder"*, *"chilling testament"*, *"navigate the landscape"*, *"shrouded in mystery"*.
5. **NOL Pertanyaan Retoris yang Langsung Dijawab Sendiri Terus-Menerus**:
   - Hindari: *"The result? Devastating."*, *"The catch? Nobody checked."* (boleh sesekali jika sangat natural, tapi jangan jadikan template tiap paragraf).
6. **NOL Pelaku Kabur (*False Agency*)**:
   - Jangan tulis *"The investigation saw errors occur"* -> tulis pelakunya langsung: *"Detectives relied on a flawed sketch."*
7. **NOL Mengulang Visual Secara Mentah**:
   - Jika di layar sudah jelas 4 pegawai bank berlari di hujan, jangan tulis *"The four scared bank clerks ran quickly in the rain."* Beri informasi psikologis/faktual yang tidak terlihat mata (*"Four unarmed clerks ran for cover, leaving the keys still dangling in the ignition."*).

### B. CIRI TULISAN MANUSIA ASLI (PERTAHANKAN)
- **Detail Konkret & Taktil**: nama benda asli (`duralumin trunks`, `Yamaha Sports 350R1`, `red highway road flare`, `green-shaded desk lamp`), jam tepat (`9:30 AM`), dan angka nyata.
- **Langsung ke Inti**: jika sebuah fakta pahit atau ironis, ucapkan dingin dan lurus tanpa dibungkus bahasa sok puitis.
- **1 Baris `dialog_epXX.csv` = 1 Shot Visual (`S001..S056`)**:
  - Kolom standar CSV wajib:
    `shot_id,timecode,act,speaker,veo_hero,silence_drop_s,editorial_overlay,narration_text`
  - Rata-rata `25–33` kata per shot (`~9–11 detik` per shot master yang dipecah lagi lewat *Sub-Beat Splitting* kamera 2.5D di tahap produksi).

---

## 3. Contoh Sebelum vs Sesudah DESLOP

- **SEBELUM (AI Slop)**:
  > *"It wasn't just a bank robbery — it was a chilling masterpiece of psychological warfare. Little did the four employees know, the calm police officer quietly orchestrating the scene was about to pull off something truly unprecedented. Let that sink in."*
- **SESUDAH (Human Investigative Voice — `B4++`)**:
  > *"A lone fake cop stole three hundred million yen in three minutes without firing a single bullet. Four unarmed bank clerks stepped straight out into the rain, left the keys in the ignition, and ran for cover while he drove away with the entire payroll."*
