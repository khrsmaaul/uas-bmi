"""Logika BMI (dipakai oleh versi web maupun versi terminal)."""

# Rentang gauge di tampilan: BMI 15 (kiri) sampai 40 (kanan)
BMI_MIN, BMI_MAX = 15.0, 40.0

KATEGORI = [
    {
        "batas": 18.5, "kunci": "under", "label": "Kurus (Underweight)",
        "warna": "#5B9BD5", "latar": "#E8F2FB",
        "judul": "Tingkatkan Asupan Nutrisi",
        "saran": "Tingkatkan asupan kalori bernutrisi (protein, karbohidrat kompleks, lemak sehat) "
                 "dan lakukan latihan beban secara teratur untuk membangun massa otot.",
    },
    {
        "batas": 25.0, "kunci": "normal", "label": "Normal (Ideal)",
        "warna": "#40916C", "latar": "#D8F3DC",
        "judul": "Pertahankan Gaya Hidup Sehat",
        "saran": "Pertahankan pola makan seimbang dan gaya hidup aktif saat ini. "
                 "Rutin berolahraga 150 menit/minggu dan cukup istirahat.",
    },
    {
        "batas": 30.0, "kunci": "over", "label": "Kelebihan Berat Badan (Overweight)",
        "warna": "#E76F51", "latar": "#FDECE3",
        "judul": "Kurangi Asupan Gula & Lemak",
        "saran": "Kurangi asupan gula dan lemak berlebih, tingkatkan aktivitas kardio "
                 "(jalan cepat, bersepeda) minimal 30 menit setiap hari.",
    },
    {
        "batas": float("inf"), "kunci": "obese", "label": "Obesitas (Obesity)",
        "warna": "#C9483B", "latar": "#F8DAD4",
        "judul": "Konsultasi Ahli Gizi Diperlukan",
        "saran": "Konsultasikan dengan ahli gizi atau tenaga medis, kurangi asupan kalori, "
                 "dan susun program latihan rutin yang terukur dan aman.",
    },
]


class InputError(ValueError):
    """Error validasi input; `field` menunjukkan kolom yang bermasalah."""
    def __init__(self, pesan, field=None):
        super().__init__(pesan)
        self.pesan = pesan
        self.field = field


def ke_angka(nilai, field):
    """Ubah input jadi float. Koma desimal (65,5) juga diterima."""
    if nilai is None or str(nilai).strip() == "":
        raise InputError("Berat badan dan tinggi badan wajib diisi dengan angka.", field)
    try:
        angka = float(str(nilai).strip().replace(",", "."))
    except ValueError:
        raise InputError("Input harus berupa angka! Silakan periksa kembali.", field)
    if angka != angka or angka in (float("inf"), float("-inf")):
        raise InputError("Input harus berupa angka! Silakan periksa kembali.", field)
    return angka


def hitung(nama, bb, tb_cm):
    """Hitung BMI dan kembalikan dict hasil. Melempar InputError jika input salah."""
    nama = (nama or "").strip()
    if not nama:
        raise InputError("Mohon isi nama lengkap Anda terlebih dahulu.", "nama")

    bb = ke_angka(bb, "bb")
    tb_cm = ke_angka(tb_cm, "tb")

    if bb <= 0 or tb_cm <= 0:
        raise InputError("Berat dan tinggi badan harus lebih besar dari 0.",
                         "bb" if bb <= 0 else "tb")
    if bb > 500 or tb_cm > 300:
        raise InputError("Nilai terlalu besar, mohon periksa kembali.",
                         "bb" if bb > 500 else "tb")

    tb_m = tb_cm / 100
    bmi = bb / (tb_m ** 2)

    kat = next(k for k in KATEGORI if bmi < k["batas"])

    # Sudut jarum gauge: -90° (BMI 15) ... 0° (27.5) ... +90° (BMI 40)
    frac = (min(max(bmi, BMI_MIN), BMI_MAX) - BMI_MIN) / (BMI_MAX - BMI_MIN)
    sudut = -90 + frac * 180

    return {
        "nama": nama,
        "bb": round(bb, 1),
        "tb": round(tb_cm, 1),
        "bmi": round(bmi, 2),
        "kategori": kat["label"],
        "kunci": kat["kunci"],
        "warna": kat["warna"],
        "latar": kat["latar"],
        "judul": kat["judul"],
        "saran": kat["saran"],
        "sudut": round(sudut, 2),
    }
