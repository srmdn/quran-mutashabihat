# Uji awal sinyal pembuka/penutup

Prototipe lokal: normalisasi token yang sudah ada, lalu perbandingan kemiripan karakter empat kata pertama atau empat kata terakhir, ambang 0,70. Ini hanya eksperimen dan bukan probabilitas atau keputusan kurasi. Ayat kurang dari empat kata dikecualikan; metode ini tidak menilai perubahan bentuk kata secara mendalam.

Sampel acak dengan seed 1251107: 12 dari 180 pasangan yang memenuhi ambang dan 12 dari 4.981 yang tidak memenuhi, setelah mengecualikan pasangan pada pairs.json dan sampel review sebelumnya. Urutan diacak; label diberikan sebelum kunci skor dibuka. Kondisi live tidak diperiksa. Penilaian satu reviewer hanya hipotesis berbasis teks, bukan pengamatan hafalan.

Hasil: memenuhi ambang 10 layak ditinjau, 1 belum pasti, 1 rendah; tidak memenuhi 0 layak ditinjau, 1 belum pasti, 11 rendah. Ukuran sampel kecil dan berstrata; angka ini bukan estimasi kinerja menyeluruh. Dari empat contoh penemuan awal, prototipe menangkap 4:99–100 dan 6:98–99, tetapi melewatkan 67:17–18 dan mengecualikan 100:1–2 karena terlalu pendek.

| Pasangan | Kelompok | Label | Alasan |
|---|---|---|---|
| 18:49–18:50 | tidak memenuhi | rendah | Pembuka dan penutup berbeda. |
| 12:48–12:49 | memenuhi | layak ditinjau | Pembuka berulang dan lanjutannya berubah. |
| 9:75–9:76 | tidak memenuhi | belum pasti | Lafaz serupa muncul di bagian dalam ayat. |
| 11:69–11:70 | tidak memenuhi | rendah | Narasi dan respons memiliki susunan berbeda. |
| 9:81–9:82 | tidak memenuhi | rendah | Penutup dan pembuka berbeda. |
| 35:20–35:21 | memenuhi | layak ditinjau | Struktur kontras dan bentuk pendek berulang. |
| 63:7–63:8 | memenuhi | layak ditinjau | Penutup berulang dengan perubahan kata akhir. |
| 17:65–17:66 | tidak memenuhi | rendah | Konteks dan struktur berbeda. |
| 34:32–34:33 | memenuhi | layak ditinjau | Penyebutan dua kelompok berbalik urutan pada pembuka. |
| 32:18–32:19 | tidak memenuhi | rendah | Pertanyaan dan penjelasannya berbeda. |
| 3:124–3:125 | memenuhi | layak ditinjau | Frasa jumlah malaikat berulang dengan angka berbeda. |
| 25:68–25:69 | tidak memenuhi | rendah | Kelanjutan ayat berbeda. |
| 7:97–7:98 | memenuhi | layak ditinjau | Pembuka sama dengan perubahan penutup. |
| 16:7–16:8 | tidak memenuhi | rendah | Struktur berbeda. |
| 18:94–18:95 | memenuhi | belum pasti | Frasa serupa ada di tengah dialog. |
| 12:8–12:9 | memenuhi | rendah | Pembuka dan akhir berbeda meski narasi berlanjut. |
| 20:53–20:54 | tidak memenuhi | rendah | Lafaz awal dan akhir berbeda. |
| 4:11–4:12 | memenuhi | layak ditinjau | Beberapa frasa waris berulang dengan perubahan bentuk dan penutup. |
| 16:85–16:86 | memenuhi | layak ditinjau | Pembuka paralel berubah pada kelompok yang disebut. |
| 82:13–82:14 | memenuhi | layak ditinjau | Dua ayat pendek berpola kontras dan berima. |
| 106:2–106:3 | tidak memenuhi | rendah | Struktur dan lafaz berbeda. |
| 4:30–4:31 | tidak memenuhi | rendah | Pembuka dan penutup berbeda. |
| 14:20–14:21 | tidak memenuhi | rendah | Pembuka dan penutup berbeda. |
| 67:20–67:21 | memenuhi | layak ditinjau | Pembuka pertanyaan berulang, kemudian lanjutannya berbeda. |
