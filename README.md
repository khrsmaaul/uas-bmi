# Kalkulator BMI

Aplikasi web sederhana untuk menghitung Body Mass Index (BMI) dari berat dan tinggi badan, lalu menampilkan kategori kesehatan dan sarannya. Dibuat dengan Python (Flask) sebagai tugas UAS.

Demo: [ISI-LINK-VERCEL-DI-SINI](https://ISI-LINK-VERCEL-DI-SINI)

## Latar belakang

Proyek ini berawal dari program Python berbasis terminal (CLI) yang meminta input nama, berat, dan tinggi badan lewat `input()`, lalu mencetak hasilnya dengan `print()`. Pada versi ini, logika yang sama dipindahkan ke aplikasi web supaya bisa dipakai lewat browser.

## Fitur

- Input nama, berat badan (kg), dan tinggi badan (cm)
- Perhitungan BMI dan penentuan kategori
- Saran kesehatan sesuai kategori
- Rentang berat badan ideal untuk tinggi badan yang dimasukkan
- Skala visual yang menunjukkan posisi BMI
- Validasi input: harus berupa angka dan lebih besar dari 0

## Rumus dan kategori

```
BMI = berat (kg) / (tinggi (m) x tinggi (m))
```

| Kategori | Rentang BMI |
|---|---|
| Kurus (Underweight) | di bawah 18,5 |
| Normal (Ideal) | 18,5 sampai 24,9 |
| Kelebihan Berat Badan (Overweight) | 25,0 sampai 29,9 |
| Obesitas (Obesity) | 30,0 ke atas |

Rentang berat ideal dihitung dari BMI 18,5 sampai 24,9 pada tinggi badan yang dimasukkan.

## Teknologi

- Python 3
- Flask (server dan template Jinja)
- HTML dan CSS (tanpa JavaScript)

## Struktur proyek

```
bmi-flask/
├── app.py              logika BMI dan route Flask
├── requirements.txt    daftar dependensi
├── templates/
│   └── index.html      tampilan halaman
└── public/
    └── style.css       gaya tampilan
```

Folder file statis bernama `public` (bukan `static`) karena Vercel hanya menyajikan file statis dari folder tersebut.

## Cara menjalankan di komputer sendiri

1. Pastikan Python 3 sudah terpasang.
2. Clone repo ini, lalu masuk ke foldernya:
   ```
   git clone URL-REPO-KAMU
   cd NAMA-FOLDER
   ```
3. Pasang dependensi:
   ```
   pip install -r requirements.txt
   ```
4. Jalankan:
   ```
   python app.py
   ```
5. Buka `http://127.0.0.1:5000` di browser.

## Cara kerja singkat

1. Form di `index.html` mengirim data ke route `/` dengan metode POST.
2. `app.py` mengubah input menjadi angka dan memvalidasinya.
3. Fungsi `hitung_bmi()` menghitung nilai BMI, lalu `tentukan_kategori()` menentukan kategori dan saran.
4. Hasilnya dikirim ke template, dan Jinja menampilkannya di halaman.

## Catatan

BMI hanya perkiraan kasar dan tidak membedakan massa otot dari lemak. Hasil aplikasi ini bukan diagnosis medis. Untuk keputusan kesehatan, konsultasikan dengan tenaga medis.
