# Project Segmentasi Musik: Deteksi Struktur Lagu Otomatis

Proyek ini merupakan implementasi sistem cerdas untuk melakukan **Segmentasi Struktur Musik** secara otomatis menggunakan teknik Pengolahan Sinyal Digital (PSD). Sistem ini mampu mengidentifikasi batas bagian lagu seperti **Intro, Verse, dan Chorus**.

## Deskripsi Proyek

Tantangan utama yang diselesaikan adalah bagaimana algoritma merespon perbedaan karakteristik antara dua genre yang kontras:

* **Genre Dangdut:** Karakteristik perkusif yang dominan (kendang) dan transisi ritmik yang tajam.
* **Genre Ballad:** Karakteristik harmonis yang dominan dengan transisi energi yang lebih halus.

## Metodologi & Fitur

Sistem ini mengintegrasikan beberapa teknik utama:

* **Preprocessing:** Digital Filtering (Butterworth Bandpass) untuk mereduksi noise pada rentang 100Hz - 8000Hz.
* **Decomposition:** Harmonic-Percussive Source Separation (HPSS) untuk memisahkan elemen melodi dan ritme.
* **Feature Extraction:** Ekstraksi fitur spektral seperti RMS, Spectral Centroid, Spectral Flux, dan 13 Koefisien MFCC.
* **Novelty Analysis:** Menggunakan Self-Similarity Matrix (SSM) dengan pendekatan Cosine Similarity dan konvolusi Checkerboard Kernel untuk menemukan titik perubahan struktur musik.

## Struktur File

* `Kel 10_Source Code.py`: Program utama dengan antarmuka grafis (GUI).
* `Source Code Perbandingan Genre.ipynb`: Notebook analisis komparatif fitur audio antar genre.
* `Lagu/`: Sampel audio uji (Ayu Ting Ting, Banda Neira, Nadin Amizah).

## Cara Menjalankan

1. Pastikan Python sudah terinstal.
2. Instal pustaka yang diperlukan:

   ```bash
   pip install librosa numpy pygame matplotlib scipy soundfile customtkinter
   ```
3. Jalankan file `Kel 10_Source Code.py` untuk membuka aplikasi GUI.
4. Pilih file audio (.wav atau .mp3) yang ingin dianalisis.
5. Tunggu hingga proses segmentasi selesai dan visualisasi hasil muncul.
6. Gunakan kontrol pemutaran untuk mendengarkan audio beserta komponennya (original, harmonik, perkusif).

## Hasil Analisis

Sistem mampu mendeteksi struktur lagu dengan akurat pada berbagai genre, memperlihatkan perbedaan karakteristik dari sisi fitur audio dan pola segmentasi. Genre Dangdut menampilkan energi dan ritme yang dinamis, sementara genre Ballad menampilkan struktur musik yang lebih harmonis dan halus.

---
