# 09 - MARIO JOOS 6-GATE RETENTION ENGINE (LONG-FORM 8-12 MIN & SHORTS)

Sistem audit dan eksekusi retensi berbasis kerangka **Mario Joos** (eks *Retention Director* MrBeast) yang digabungkan permanen dengan **POV-MC + 8 Psikologi Kasino + `S-POV2` Stickman Cinema**.

Tujuan utamanya satu: **memangkas drop retensi di menit `0:15 - 3:00` (penyakit paling umum video AI/faceless di pasar US)** dan menaikkan *Viewer Satisfaction* agar algoritma YouTube mendorong video ke audiens dingin (*Browse / Suggested*).

---

## GATE 1 - Berpikir di 3 Level Berbeda (Wajib Lolos Semua!)

Sebelum mengunci `MASTER_SCRIPT.md`, periksa naskah di 3 lapisan ini:

1. **Mechanical Level (Struktur & Logika Premis)**:
   - Apakah premis video terjawab secara logis dari awal sampai akhir?
   - Apakah setiap segmen/babak punya alasan eksistensi yang jelas sehingga penonton **tidak pernah bingung *"kenapa kita tiba-tiba bahas ini?"***?
2. **Experiential Level (Nilai Nyata per Blok `5-10 Detik`)**:
   - Bagi seluruh naskah menjadi blok **`5-10 detik`** (~15-30 kata).
   - Setiap blok WAJIB memberi minimal satu dari dua nilai ini:
     - **Practical Relevance**: Penonton belajar hal baru / makin paham mekanisme / tahu cara bertahan.
     - **Emotional Relevance**: Penonton merasakan tegang, penasaran, kaget, lega, atau miris.
   - **Hukum Mario Joos**: *"Jika dua momen melakukan hal yang sama atau terasa terlalu mirip, itu pemborosan."*
3. **Narrative Level (Kausalitas & Progresi Cerita)**:
   - Apakah yang terjadi di Scene A **memengaruhi** apa yang terjadi di Scene B?
   - Apakah posisi MC (penonton) **berkembang** dari awal sampai akhir?
   - Video yang hanya berupa daftar fakta acak terasa tidak imersif dan membuat retensi anjlok cepat.

---

## GATE 2 - Kill-Test *Implied Repetition* & *Non-Progressive Scenes*

Lakukan pemeriksaan brutal pada setiap adegan sebelum masuk produksi suara & gambar:

1. **Hapus *Implied Repetition* (Pengulangan Makna Tersirat)**:
   - Bukan cuma melarang kata yang sama, tapi melarang **pesan inti yang sama** dibungkus kalimat berbeda.
   - *Contoh gagal*: Menit `1:10` bilang *"udara makin dingin dan jari kamu mati rasa"*, lalu menit `1:25` bilang *"suhu turun drastis bikin tanganmu kaku nggak bisa gerak"*. Maknanya sama persis -> **POTONG salah satunya atau eskalasikan ke konsekuensi baru!**
2. **Hapus *Non-Progressive Scenes* (Adegan Jalan di Tempat)**:
   - Uji `STATE BEFORE` vs `STATE AFTER` di setiap adegan:
     - Sebelum adegan ini, penonton tahu / berada di posisi `X`.
     - Sesudah adegan ini, penonton wajib berada di posisi `Y` (`Y != X`: taruhan naik, rahasia terbuka, pilihan berubah, atau keadaan MC memburuk/membaik).
     - Jika `BEFORE == AFTER` -> **HAPUS ADEGAN ITU.**

---

## GATE 3 - Filter *Wide Appeal* (Daya Tarik Luas, Nol Alienasi!)

Kunci tembus jutaan views di US/Global adalah membuat premis menarik tanpa mengasingkan penonton awam:
1. **Potong Referensi Asing / Keluar Jalur**: Jangan menyisipkan analogi niche sempit, olahraga lokal, meme musiman, atau istilah teknis yang tidak langsung nyambung dengan premis (*"jangan bahas pemain bola di video masak"*).
2. **Uji Lintas 5 Dimensi**:
   - **Demografi & Geografi**: Apakah penonton usia 16 maupun 45 tahun dari kota mana pun langsung paham dalam 1 detik?
   - **Kemampuan Kognitif**: Jika harus menyebut istilah sains/keuangan/sejarah (misal *melatonin*, *margin call*, *radiation sievert*), langsung terjemahkan dalam 1 kalimat ke efek fisiknya di tubuh atau dompet MC!
   - **Perilaku & Psikografi**: Kaitkan selalu ke pengalaman universal manusia (tidur, uang, rasa takut salah langkah, ego merasa aman).

---

## GATE 4 - Visual Craft & Anti-Rushed Polish (*"The Audience Knows"*)

- **65% Google Flow `2K` `S-POV2` Stickman + 35% Motion Graphics/Interstitial Cards**: Visual wajib menceritakan adegan (*visual story*), bukan slide foto tempelan.
- Penonton langsung bisa membedakan video yang dibuat dengan niat vs video yang diburu-buru (*"Too many people think they can just cheap out on their audience and not go above and beyond. The audience knows."*).
- Setiap segmen `15-25 detik` wajib memiliki variasi visual (ganti sudut kamera `FP-GLOVES -> OTS -> Extreme Close-Up -> Lab Diagram/Interstitial Card`).

---

## GATE 5 - Evolusi Musik Multi-Layer (`Tone.js` Stem Addition/Removal) + Dual SFX

**HUKUM BARU AUDIO LONG-FORM (`8-12 MENIT`)**:
- **DILARANG memutar 1 loop musik yang sama persis datar selama 2 menit!**
- Gunakan skrip [`scripts/render_tone_evolving_stems_longform.py`](./scripts/render_tone_evolving_stems_longform.py) untuk merender **3 layer stem terpisah per mood (`base`, `mid`, `top`)** pada `48kHz stereo` (**HARAM `Tone.Freeverb`**, wajib `Tone.FeedbackDelay`!):
  - **Setup (`0-20s`)**: Putar `base` saja (intim, ruang bernapas).
  - **Eskalasi (`20-45s`)**: Tambah `mid` (bass/arp masuk -> energi naik tanpa ganti lagu mendadak!).
  - **Tekanan Puncak (`45-75s`)**: Tambah `top` (perkusi/detak jantung masuk -> urgensi tinggi).
  - **Momen Refleksi / Pengakuan**: **Cabut `top` & `mid`**, sisakan `base` tipis agar emosi menohok!
  - **5 Dead Silence Drops (`0.60-0.80s`)**: Potong **semua 3 layer + SFX ke `-inf`** tepat sebelum puncak twist (`Build -> Drop -> Hit`).
- **Dual SFX Wajib**: Gabungkan **Diegetic SFX** (suara fisik di dalam dunia cerita: pintu besi, jam dinding, keyboard, kertas, hujan) + **Non-Diegetic SFX** (`earshot` riser, sub-swell, whoosh, sting) agar otak penonton tidak pernah *understimulated*.

---

## GATE 6 - Dual Enjoyment (*Hedonic* + *Eudaimonic*) & *Peak-End Rule*

1. **Hedonic Enjoyment (Kenikmatan Sensorik)**: Visual tajam `2K`, animasi mulus, akting TTS 6-mode manusiawi, evolusi musik multi-stem, SFX rapat.
2. **Eudaimonic Enjoyment (Kedalaman & Makna Pribadi)**: Setelah video habis, penonton membawa pulang 1 wawasan tajam tentang psikologi, uang, keselamatan, atau cara berpikir mereka sendiri.
3. **Peak-End Rule (Kahneman)**:
   - Rancang **1 Peak Emosi Terkuat** di 65-80% durasi (kombinasi Near-Miss Head Fake + Dead Silence Drop + Money Line).
   - Rancang **1 End Paling Memuaskan** (Full-Circle Bookend yang menyambung ke detik `0:01` + 1 kalimat dingin yang membekas, nol penutup datar atau mengemis subscribe berlebihan).

---

## Scorecard Audit Pra-Produksi (Wajib Lampirkan di Bawah `MASTER_SCRIPT.md`)

| Gate Mario Joos | Pertanyaan Uji Wajib | Status (`PASS / FIX`) |
| :--- | :--- | :---: |
| **1. 3-Level Alignment** | Mechanical logis? Tiap 5-10s punya nilai praktis/emosi? Narrative sebab-akibat? | `[ ]` |
| **2. Zero Repetition & Progression** | 0 *implied repetition*? 0 *non-progressive scene* (`BEFORE != AFTER`)? | `[ ]` |
| **3. Wide Appeal Filter** | 0 jargon asing tanpa terjemahan instan? 0 referensi niche yang mengasingkan? | `[ ]` |
| **4. Visual Polish** | 65% `S-POV2 2K` + 35% diagram/interstitial? 0 kesan diburu-buru? | `[ ]` |
| **5. Evolving Stems + Dual SFX** | Peta `Tone.js` `base/mid/top` berubah tiap 15-25s? Ada diegetic + non-diegetic SFX? | `[ ]` |
| **6. Hedonic + Eudaimonic + Peak-End** | Nikmat ditonton + ada makna membekas + 1 Peak kuat + 1 Full-Circle End? | `[ ]` |
