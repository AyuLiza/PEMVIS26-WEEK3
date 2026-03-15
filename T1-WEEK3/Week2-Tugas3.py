# Aplikasi Form Login
# Nama: AYU LIZA PUTRI WIWAHA
# NIM: F1D02310003
# Kelas: D

import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton,
    QLineEdit, QCheckBox, QVBoxLayout, QHBoxLayout
)
from PySide6.QtCore import Qt

class LoginForm(QWidget):
    def __init__(self):
        super().__init__()
        self.setup_ui()

    # fungsi untuk membuat tampilan login
    def setup_ui(self):
        self.setWindowTitle("Login")
        self.setFixedSize(300, 400)

        # layout utama
        main_layout = QVBoxLayout()
        main_layout.setSpacing(10)
        main_layout.setContentsMargins(15, 15, 15, 15)

        # judul form login
        title = QLabel("LOGIN")
        title.setAlignment(Qt.AlignCenter)
        title.setFixedHeight(40)

        title.setStyleSheet("""
            background:#9B59B6;
            color:white;
            font-weight:bold;
            font-size:16px;
            padding:4px;
            border-radius:5px;
        """)

        # style awal untuk field input
        self.style_awal = """
            background:white;
            border:2px solid #ccc;
            border-radius:6px;
            padding:10px;
        """

        # bagian username
        username_layout = QVBoxLayout()
        username_layout.setSpacing(3)

        label_username = QLabel("Username:")

        # field input username
        self.input_username = QLineEdit()
        self.input_username.setPlaceholderText("Masukkan Username")
        self.input_username.setStyleSheet(self.style_awal)

        username_layout.addWidget(label_username)
        username_layout.addWidget(self.input_username)

        # bagian password
        password_layout = QVBoxLayout()
        password_layout.setSpacing(3)

        label_password = QLabel("Password:")

        # field input password
        self.input_password = QLineEdit()
        self.input_password.setPlaceholderText("Masukkan Password")
        self.input_password.setEchoMode(QLineEdit.EchoMode.Password)
        self.input_password.setStyleSheet(self.style_awal)

        password_layout.addWidget(label_password)
        password_layout.addWidget(self.input_password)

        # checkbox untuk menampilkan password
        self.checkbox = QCheckBox("Tampilkan Password")
        self.checkbox.stateChanged.connect(self.toggle_password)

        # layout untuk tombol
        btn_layout = QHBoxLayout()

        # tombol login
        self.btn_login = QPushButton("Login")
        self.btn_login.setStyleSheet("""
        QPushButton{
            background:#27ae60;
            color:white;
            border:none;
            padding:10px;
            border-radius:6px;
        }
        QPushButton:hover{
            background:#219150;
        }
        """)
        self.btn_login.clicked.connect(self.login)

        # tombol reset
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

        # menambahkan tombol ke layout
        btn_layout.addWidget(self.btn_login)
        btn_layout.addWidget(self.btn_reset)

        # label untuk menampilkan hasil login
        self.label_hasil = QLabel("")
        self.label_hasil.setWordWrap(True)

        # menambahkan semua komponen ke layout utama
        main_layout.addWidget(title)
        main_layout.addLayout(username_layout)
        main_layout.addLayout(password_layout)
        main_layout.addWidget(self.checkbox)
        main_layout.addLayout(btn_layout)
        main_layout.addWidget(self.label_hasil)

        self.setLayout(main_layout)

    # fungsi untuk menampilkan atau menyembunyikan password
    def toggle_password(self):
        if self.checkbox.isChecked():
            self.input_password.setEchoMode(QLineEdit.EchoMode.Normal)
        else:
            self.input_password.setEchoMode(QLineEdit.EchoMode.Password)

    # fungsi untuk proses login
    def login(self):
        username = self.input_username.text()
        password = self.input_password.text()

        # validasi username dan password
        if username == "admin" and password == "12345":

            # menampilkan pesan login berhasil
            self.label_hasil.setText(f"Login berhasil! Selamat datang, {username}.")
            self.label_hasil.setStyleSheet("""
                background:#d4edda;
                border-left:5px solid #28a745;
                padding:10px;
                border-radius:6px;
            """)

            # mengubah warna field menjadi hijau
            style_berhasil = """
                background:#dfeee4;
                border:1px solid #2ecc71;
                border-radius:6px;
                padding:8px;
            """

            self.input_username.setStyleSheet(style_berhasil)
            self.input_password.setStyleSheet(style_berhasil)

        else:

            # menampilkan pesan login gagal
            self.label_hasil.setText("Login gagal! Username atau password salah.")
            self.label_hasil.setStyleSheet("""
                background:#f8d7da;
                border-left:5px solid #dc3545;
                padding:10px;
                border-radius:6px;
            """)

            # mengubah warna field menjadi merah
            style_salah = """
                background:#f8d7da;
                border:1px solid #e74c3c;
                border-radius:6px;
                padding:8px;
            """

            self.input_username.setStyleSheet(style_salah)
            self.input_password.setStyleSheet(style_salah)

        # setelah login field tidak bisa diedit
        self.input_username.setDisabled(True)
        self.input_password.setDisabled(True)

    # fungsi untuk mengembalikan form ke kondisi awal
    def reset(self):
        self.input_username.clear()
        self.input_password.clear()

        # menghapus pesan hasil login
        self.label_hasil.setText("")
        self.label_hasil.setStyleSheet("")

        # mengembalikan style field seperti awal
        self.input_username.setStyleSheet(self.style_awal)
        self.input_password.setStyleSheet(self.style_awal)

        # mengaktifkan kembali field input
        self.input_username.setDisabled(False)
        self.input_password.setDisabled(False)


app = QApplication(sys.argv)
window = LoginForm()
window.show()
sys.exit(app.exec())