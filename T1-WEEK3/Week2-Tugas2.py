# Aplikasi Konversi Suhu
# Nama: AYU LIZA PUTRI WIWAHA
# NIM: F1D02310003
# Kelas: D

import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel,
    QPushButton, QLineEdit, QVBoxLayout, QHBoxLayout
)
from PySide6.QtCore import Qt


class KonversiSuhu(QWidget):
    def __init__(self):
        super().__init__()
        self.setup_ui()

    # fungsi untuk membuat tampilan aplikasi konversi suhu
    def setup_ui(self):
        self.setWindowTitle("Konversi Suhu")
        self.resize(420,300)

        # layout utama
        main_layout = QVBoxLayout()
        main_layout.setSpacing(10)
        main_layout.setContentsMargins(20,20,20,20)

        # judul aplikasi
        judul = QLabel("KONVERSI SUHU")
        judul.setAlignment(Qt.AlignCenter)
        judul.setStyleSheet("""
            font-size:18px;
            font-weight:bold;
            padding:12px;
            background:#3498DB;
            color:white;
            border-radius:6px;
        """)

        # label untuk input suhu
        label_input = QLabel("Masukkan Suhu (Celsius):")

        # field input celsius
        self.input_celsius = QLineEdit()
        self.input_celsius.setPlaceholderText("Masukkan suhu")
        self.input_celsius.setStyleSheet("""
            padding:10px;
            border:2px solid #ccc;
            border-radius:6px;
            font-size:14px;
        """)

        # layout untuk tombol konversi
        tombol_layout = QHBoxLayout()

        # tombol konversi
        self.btn_fahrenheit = QPushButton("Fahrenheit")
        self.btn_kelvin = QPushButton("Kelvin")
        self.btn_reamur = QPushButton("Reamur")

        # style tombol
        for btn in [self.btn_fahrenheit, self.btn_kelvin, self.btn_reamur]:
            btn.setStyleSheet("""
                QPushButton{
                    padding:10px;
                    background:#3498DB;
                    color:white;
                    border:none;
                    border-radius:6px;
                    font-size:14px;
                }
                QPushButton:hover{
                    background:#2e6f9c;
                }
            """)
        
        # menambahkan tombol ke layout
        tombol_layout.addWidget(self.btn_fahrenheit)
        tombol_layout.addWidget(self.btn_kelvin)
        tombol_layout.addWidget(self.btn_reamur)

        # menghubungkan tombol dengan fungsi konversi
        self.btn_fahrenheit.clicked.connect(self.fahrenheit)
        self.btn_kelvin.clicked.connect(self.kelvin)
        self.btn_reamur.clicked.connect(self.reamur)

        # label untuk menampilkan hasil konversi
        self.label_hasil = QLabel("Hasil Konversi:")
        self.label_hasil.setWordWrap(True)
        self.label_hasil.setStyleSheet("""
            background:#CCE5FF;
            border-left:5px solid #004085;
            padding:15px;
            border-radius:6px;
            font-size:14px;
        """)

        # menyusun semua komponen ke layout utama
        main_layout.addWidget(judul)
        main_layout.addWidget(label_input)
        main_layout.addWidget(self.input_celsius)
        main_layout.addLayout(tombol_layout)
        main_layout.addWidget(self.label_hasil)

        self.setLayout(main_layout)

    # fungsi untuk mengambil input dan validasi angka
    def ambil_input(self):
        text = self.input_celsius.text()

        try:
            value = float(text)

            # jika input valid maka field berubah menjadi hijau
            self.input_celsius.setStyleSheet("""
                padding:10px;
                border:2px solid #2ecc71;
                border-radius:6px;
                font-size:14px;
                background:#dfeee4;
            """)

            return value

        except ValueError:

            # jika input tidak valid maka field menjadi merah
            self.input_celsius.setStyleSheet("""
                padding:10px;
                border:2px solid #e74c3c;
                border-radius:6px;
                font-size:14px;
                background:#f8d7da;
            """)

            return None

    # fungsi konversi suhu ke fahrenheit
    def fahrenheit(self):
        c = self.ambil_input()
        if c is None:
            return

        hasil = (c * 9/5) + 32

        self.label_hasil.setText(
            f"<b>Hasil Konversi:</b><br><br>{c:.2f} Celsius = {hasil:.2f} Fahrenheit"
        )

    # fungsi konversi suhu ke kelvin
    def kelvin(self):
        c = self.ambil_input()
        if c is None:
            return

        hasil = c + 273.15

        self.label_hasil.setText(
            f"<b>Hasil Konversi:</b><br><br>{c:.2f} Celsius = {hasil:.2f} Kelvin"
        )

    # fungsi konversi suhu ke reamur
    def reamur(self):
        c = self.ambil_input()
        if c is None:
            return

        hasil = c * 4/5

        self.label_hasil.setText(
            f"<b>Hasil Konversi:</b><br><br>{c:.2f} Celsius = {hasil:.2f} Reamur"
        )


app = QApplication(sys.argv)
window = KonversiSuhu()
window.show()
sys.exit(app.exec())