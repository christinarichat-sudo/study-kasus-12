STUDI KASUS 12 – SISTEM ANTREAN TRIAGE IGD RS KANJURUHAN MEDIKA

Identitas Mahasiswa

- Nama: Christian Richard Tanggela
- NIM: 250403010025
- Program Studi: Teknik Informatika
- Mata Kuliah: Struktur Data dan Algoritma
- Materi: Min-Heap dan Priority Queue

Deskripsi

Program ini merupakan simulasi sistem antrean pasien Instalasi Gawat Darurat (IGD) menggunakan struktur data Min-Heap.

Sistem ini dibuat untuk mengatasi kelemahan antrean biasa (FIFO), yaitu pasien yang datang lebih dahulu selalu dilayani lebih dahulu tanpa memperhatikan tingkat kegawatdaruratan.

Dengan menggunakan Min-Heap, pasien dengan tingkat keparahan paling tinggi akan mendapatkan prioritas pelayanan terlebih dahulu.

Tujuan

1. Memahami konsep struktur data Min-Heap.
2. Mengimplementasikan algoritma Heapify Up (Sift-Up).
3. Mengimplementasikan algoritma Heapify Down (Sift-Down).
4. Memahami operasi Extract Min.
5. Membuat fitur Peek Next Patient.
6. Mengimplementasikan Priority Queue menggunakan Python.

Tingkat Prioritas Pasien

Level| Kategori| Keterangan
1| Resusitasi / Kritis| Prioritas tertinggi
2| Emergensi| Prioritas tinggi
3| Urgensi| Prioritas sedang
4| Semi-Urgensi| Prioritas rendah
5| Non-Urgensi| Prioritas terendah

Catatan: Angka prioritas semakin kecil berarti tingkat kegawatdaruratan semakin tinggi.

Data Pasien

No| Nama| Keluhan| Prioritas
1| Andi| Demam Tinggi| 3
2| Budi| Flu Ringan| 5
3| Citra| Serangan Jantung| 1
4| Deni| Patah Tulang| 2
5| Eka| Luka Ringan| 4
6| Fajar| Sesak Napas Berat| 1

Fitur Program

- "enqueue()" : Memasukkan pasien ke antrean.
- "_sift_up()" : Mengatur posisi elemen ke atas.
- "_sift_down()" : Mengatur posisi elemen ke bawah.
- "extract_min()" : Mengeluarkan pasien dengan prioritas tertinggi.
- "peek_next_patient()" : Melihat pasien paling kritis tanpa menghapusnya.
- "tampilkan_heap()" : Menampilkan isi Min-Heap.
- "proses_semua_pasien()" : Memproses seluruh pasien berdasarkan prioritas.

Struktur Folder

Studi_Kasus_12/
│
├── studi_kasus_12.py
├── README.md
│
└── screenshot/
    ├── hasil_program.png
    └── proses_heap.png

Cara Menjalankan Program

1. Buka folder proyek menggunakan Visual Studio Code.
2. Pastikan Python sudah terinstal.
3. Buka terminal pada VS Code.
4. Jalankan perintah berikut:

python studi_kasus_12.py

5. Program akan menampilkan isi Min-Heap dan urutan pelayanan pasien.

Hasil Pengujian
## Hasil Pengujian

Berikut merupakan hasil running program Sistem Antrean Triage IGD menggunakan Python.

![Hasil Running Program](screenshot/hasil.png)

Urutan pasien yang keluar berdasarkan tingkat prioritas:

Urutan| Nama Pasien| Level
1| Citra| 1
2| Fajar| 1
3| Deni| 2
4| Andi| 3
5| Eka| 4
6| Budi| 5

Pasien dengan prioritas yang sama tetap mengikuti urutan kedatangan.

Kompleksitas Waktu

Operasi| Kompleksitas
Enqueue| O(log n)
Heapify Up| O(log n)
Heapify Down| O(log n)
Extract Min| O(log n)
Peek Next Patient| O(1)

Kesimpulan

Berdasarkan studi kasus ini, struktur data Min-Heap dapat digunakan untuk membuat sistem antrean pasien IGD berdasarkan tingkat kegawatdaruratan.

Dengan algoritma Heapify Up, Heapify Down, Extract Min, dan Peek Next Patient, proses pengelolaan antrean menjadi lebih terstruktur dan efisien.

Program ini merupakan simulasi pembelajaran struktur data dan bukan sistem medis untuk menentukan keputusan klinis secara langsung.

---

