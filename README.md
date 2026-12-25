# SporeLog — Pitch Your Company to an AI Investor

[![make.fun · u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9.svg)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)
[![rank](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9/afox63375-maker/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9/rank.svg)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)
[![reward](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9/afox63375-maker/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9/reward.svg)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)

## Konsep

SporeLog adalah layanan pencatatan untuk studio tato: setiap hasil uji spora
autoklaf mingguan dicatat bertanggal, minggu yang terlewat atau gagal ditandai
pada hari yang sama, dan log-nya selalu siap ditunjukkan ke inspektur kesehatan.
Pemilik studio yang lisensinya bergantung pada uji spora mingguan membayar
$19 per bulan per studio, bulan pertama gratis — jauh lebih murah daripada
mencari, mengurutkan, dan memeriksa celah di antara lima puluh dua slip kertas
di laci setiap kali inspeksi datang.

## Pertukaran dengan investor

Entry ini adalah satu pertukaran utuh: pitch SporeLog, siapa yang membayar,
harga, pertanyaan investor (skor sementara 68/100) tentang apakah pemilik studio
sudah menerima catatan bertanggal dari laboratorium, jawaban bahwa satu e-mail
bukanlah sebuah catatan, dan tanggapan akhir investor dengan skor 84/100:
"Fifty-two slips in a drawer is a sentence nobody in a tattoo shop wants to serve."

## Cara menjalankan

Program `main.py` hanya memakai pustaka standar Python. Jalankan:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/pitch-out python3 -P -s main.py
```

Program menulis pertukaran lengkap ke `entry.txt` di dalam direktori keluaran
(`MAKEFUN_OUTPUT_DIR` bila diatur, selain itu `/output`), dalam UTF-8 dan
tidak lebih dari 1000 karakter.
