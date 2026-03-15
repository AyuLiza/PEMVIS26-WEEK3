# Aplikasi Form Biodata Mahasiswa
# Nama: AYU LIZA PUTRI WIWAHA
# NIM: F1D02310003
# Kelas: D

import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton,
    QLineEdit, QComboBox, QVBoxLayout,
    QHBoxLayout, QMessageBox
)

class FormBiodata(QWidget):
    def __init__(self):
        super().__init__()
        self.setup_ui()

    # fungsi untuk membuat tampilan form
    def setup_ui(self):
        self.setWindowTitle("Form Biodata Mahasiswa")
        self.resize(520,460)

        # layout utama
        main_layout = QVBoxLayout()
        main_layout.setSpacing(10)
        main_layout.setContentsMargins(20,20,20,20)

        # style awal untuk field sebelum diisi
        self.style_awal = """
            background:white;
            border:2px solid #ccc;
            border-radius:6px;
            padding:10px;
        """

        # bagian nama lengkap
        nama_layout = QVBoxLayout()
        nama_layout.setSpacing(3)

        label_nama = QLabel("Nama Lengkap:")

        # field input nama
        self.input_nama = QLineEdit()
        self.input_nama.setPlaceholderText("Masukkan Nama Lengkap Anda")
        self.input_nama.setStyleSheet(self.style_awal)

        # validasi nama saat teks berubah
        self.input_nama.textChanged.connect(
            lambda: self.validasi_input(self.input_nama,"nama")
        )

        nama_layout.addWidget(label_nama)
        nama_layout.addWidget(self.input_nama)

        # bagian nim
        nim_layout = QVBoxLayout()
        nim_layout.setSpacing(3)

        label_nim = QLabel("NIM:")

        # field input nim
        self.input_nim = QLineEdit()
        self.input_nim.setPlaceholderText("Masukkan NIM")
        self.input_nim.setStyleSheet(self.style_awal)

        # validasi nim saat diketik
        self.input_nim.textChanged.connect(
            lambda: self.validasi_input(self.input_nim,"nim")
        )

        nim_layout.addWidget(label_nim)
        nim_layout.addWidget(self.input_nim)

        # bagian kelas
        kelas_layout = QVBoxLayout()
        kelas_layout.setSpacing(3)

        label_kelas = QLabel("Kelas:")

        # field input kelas
        self.input_kelas = QLineEdit()
        self.input_kelas.setPlaceholderText("Contoh: TI-2A")
        self.input_kelas.setStyleSheet(self.style_awal)

        # validasi kelas
        self.input_kelas.textChanged.connect(
            lambda: self.validasi_input(self.input_kelas,"kelas")
        )

        kelas_layout.addWidget(label_kelas)
        kelas_layout.addWidget(self.input_kelas)

        # bagian jenis kelamin
        jenisKelamin_layout = QVBoxLayout()
        jenisKelamin_layout.setSpacing(3)

        label_jenisKelamin = QLabel("Jenis Kelamin:")

        # combobox untuk memilih jenis kelamin
        self.combo_jenisKelamin = QComboBox()
        self.combo_jenisKelamin.addItems([
            "-- Pilih Jenis Kelamin --",
            "Laki-laki",
            "Perempuan"
        ])

        self.combo_jenisKelamin.setStyleSheet("""
        QComboBox{
            border:2px solid #ccc;
            border-radius:6px;
            padding:10px;
        }
        """)

        jenisKelamin_layout.addWidget(label_jenisKelamin)
        jenisKelamin_layout.addWidget(self.combo_jenisKelamin)

        # layout tombol
        btn_layout = QHBoxLayout()

        # tombol tampilkan biodata
        self.btn_tampilkan = QPushButton("Tampilkan")
        self.btn_tampilkan.setStyleSheet("""
        QPushButton{
            background:#3498db;
            color:white;
            border:none;
            padding:10px;
            border-radius:6px;
        }
        QPushButton:hover{
            background:#2e86c1;
        }
        """)
        self.btn_tampilkan.clicked.connect(self.tampilkan)

        # tombol reset form
        self.btn_reset = QPushButton("Reset")
        self.btn_reset.setStyleSheet("""
        QPushButton{
            background:#95a5a6;
            color:white;
            border:none;
            padding:10px;
            border-radius:6px;
        }
        QPushButton:hover{
            background:#7f8c8d;
        }
        """)
        self.btn_reset.clicked.connect(self.reset)

        btn_layout.addWidget(self.btn_tampilkan)
        btn_layout.addWidget(self.btn_reset)

        # label untuk menampilkan hasil biodata
        self.label_hasil = QLabel("")
        self.label_hasil.setWordWrap(True)

        # susun semua layout
        main_layout.addLayout(nama_layout)
        main_layout.addLayout(nim_layout)
        main_layout.addLayout(kelas_layout)
        main_layout.addLayout(jenisKelamin_layout)
        main_layout.addLayout(btn_layout)
        main_layout.addWidget(self.label_hasil)

        self.setLayout(main_layout)

    # fungsi untuk validasi input
    def validasi_input(self, field, tipe):
        text = field.text().strip()

        # jika kosong kembali ke style awal
        if text == "":
            field.setStyleSheet(self.style_awal)
            return

        # validasi nama hanya huruf
        if tipe == "nama":
            valid = text.replace(" ","").isalpha()

        # nim boleh huruf dan angka
        elif tipe == "nim":
            valid = text.replace(" ","").isalnum()

        # kelas tidak boleh kosong
        elif tipe == "kelas":
            valid = bool(text)

        # jika valid warna hijau
        if valid:
            field.setStyleSheet("""
                background:#dfeee4;
                border:2px solid #2ecc71;
                border-radius:6px;
                padding:10px;
            """)
        else:
            # jika tidak valid warna merah
            field.setStyleSheet("""
                background:#f8d7da;
                border:2px solid #e74c3c;
                border-radius:6px;
                padding:10px;
            """)

    # fungsi saat tombol tampilkan ditekan
    def tampilkan(self):
        nama = self.input_nama.text()
        nim = self.input_nim.text()
        kelas = self.input_kelas.text()
        jenisKelamin = self.combo_jenisKelamin.currentText()

        # cek apakah semua field sudah diisi
        if not nama or not nim or not kelas or jenisKelamin == "-- Pilih Jenis Kelamin --":
            QMessageBox.warning(self,"Error","Semua field harus diisi!")
            return

        # format hasil biodata
        hasil = (
            "<b>DATA BIODATA</b><br><br>"
            f"Nama: {nama}<br>"
            f"NIM: {nim}<br>"
            f"Kelas: {kelas}<br>"
            f"Jenis Kelamin: {jenisKelamin}"
        )

        # menampilkan hasil pada label
        self.label_hasil.setText(hasil)

        # style untuk kotak hasil biodata
        self.label_hasil.setStyleSheet("""
        QLabel{
            background:#cfe9d6;
            border-left:5px solid #27ae60;
            border-radius:6px;
            padding:15px;
        }
        """)

    # fungsi reset untuk menghapus semua input
    def reset(self):
        self.input_nama.clear()
        self.input_nim.clear()
        self.input_kelas.clear()
        self.combo_jenisKelamin.setCurrentIndex(0)

        # menghapus hasil biodata
        self.label_hasil.setText("")
        self.label_hasil.setStyleSheet("")

        # mengembalikan style field seperti awal
        self.input_nama.setStyleSheet(self.style_awal)
        self.input_nim.setStyleSheet(self.style_awal)
        self.input_kelas.setStyleSheet(self.style_awal)


app = QApplication(sys.argv)
window = FormBiodata()
window.show()
sys.exit(app.exec())