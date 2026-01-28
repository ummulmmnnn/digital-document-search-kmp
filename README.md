# 🔍 Sistem Pencarian Dokumen Digital (Algoritma KMP)

## 👥 Anggota Kelompok
- **UMMUL MU'MININ** - 105841117323
- **ANDI NAILAH MASHFUFAH SULFA** - 105841116623

---

## 📖 Deskripsi Proyek
Proyek ini dikembangkan untuk mempermudah pencarian informasi spesifik dalam sekumpulan dokumen digital yang tebal. Dengan memanfaatkan keunggulan algoritma KMP, sistem mampu memindai teks dalam PDF tanpa harus melakukan perbandingan karakter yang berulang, sehingga performa tetap optimal meskipun jumlah dokumen yang diproses bertambah banyak.

## ✨ Fitur Utama
- **Pencarian Cepat KMP**: Implementasi fungsi kegagalan (*failure function*) untuk efisiensi waktu $O(n+m)$.
- **Ekstraksi PDF Otomatis**: Membaca konten teks langsung dari file PDF yang tersimpan di direktori server.
- **Ranking Relevansi**: Menampilkan hasil berdasarkan frekuensi kemunculan kata kunci terbanyak secara menurun.
- **Antarmuka Modern**: UI responsif bertema *Glassmorphism* menggunakan Flask dan Jinja2.
- **Normalisasi Teks**: Dukungan pencarian *case-insensitive* melalui tahap *case folding*.

## 🧠 Penjelasan Algoritma
Algoritma **Knuth-Morris-Pratt (KMP)** bekerja melalui dua tahapan utama:
1. **Tahap Pre-processing**: Membuat tabel **LPS (Longest Proper Prefix which is also Suffix)** dari kata kunci. Tabel ini menyimpan informasi tentang pola repetisi dalam pola pencarian.
2. **Tahap Pencocokan**: Saat memindai teks PDF, jika terjadi ketidakcocokan, algoritma menggunakan tabel LPS untuk menentukan posisi karakter berikutnya tanpa mengulang pemindaian dari awal pola.



## 🛠️ Teknologi yang Digunakan
- **Bahasa Pemrograman**: Python 3.x
- **Framework Web**: Flask
- **Pustaka PDF**: PyPDF2
- **Frontend**: HTML5, CSS3 (Custom Glassmorphism Design)

## 📁 Struktur Direktori
```text
.
├── app.py              # Logika utama Flask dan implementasi algoritma KMP
├── static/             # File aset (CSS, Gambar)
├── templates/          # Template tampilan HTML (index.html)
├── datasets/           # Folder database file PDF
└── README.md           # Dokumentasi lengkap proyek
