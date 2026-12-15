# Iterasi Solver Minimum Vertex Cover

Dokumen ini mencatat tiga kandidat versi solver minimum vertex cover yang dibangun selama iterasi lokal.

## Kandidat Versi

### v1 — DITOLAK

- Varian pertama menggunakan bound berupa partisi independent set pada pencarian MIS.
- Bound ini tidak valid untuk MIS karena satu kelas independent set bisa diambil lebih dari satu vertexnya.
- Pendekatan ini menghasilkan jawaban yang salah pada graf padat, sehingga v1 ditolak.

### v2 — DITERIMA

- Bound diperbaiki menjadi clique cover: himpunan kandidat `P` dipartisi menjadi clique.
- Partisi ini memberikan bound yang valid karena MIS dapat mengambil maksimal satu vertex dari setiap clique.
- Semua referensi lokal cocok, sehingga v2 diterima.

### v3 — DIPILIH FINAL

- v3 merupakan v2 dengan prune tambahan `size + popcount(P) <= best`, yang dijalankan sebelum penghitungan clique cover.
- Prune ini membuat v3 sedikit lebih cepat pada batch berat.
- v3 dipilih sebagai versi final.

## Pengukuran Waktu

Pengukuran berikut adalah waktu dinding lokal, tanpa startup Python, dengan 64 graf per batch.

| Batch | v2 | v3 |
|---|---:|---:|
| practice | 0.093 s | 0.106 s |
| random-regular-64 | 0.143 s | 0.138 s |
| dense-64 | 0.102 s | 0.097 s |

Waktu medan grader per batch yang terukur adalah 0.105–0.143 s, dengan median 0.109 s. Seluruhnya jauh di bawah cap 1.9 s.

## Verifikasi

- Cross-check brute-force secara exhaustive terhadap 1299 graf berhasil: 1299/1299 graf lulus.
- Sebelas graf spesial juga diperiksa: C5, C40, Petersen, K(7,2), K(8,2), Q5, Paley 17, Paley 29, Paley 37, Möbius ladder 40, dan Grötzsch. Semuanya cocok dengan jawaban eksak.
