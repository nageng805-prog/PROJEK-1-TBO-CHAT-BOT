from engine import Engine
from database import simpan_donasi

class ChatbotFSM:

    def __init__(self):

        self.state = "START"
        self.engine = Engine()

        self.nama = ""
        self.kampanye = ""
        self.nominal = 0
        self.metode = ""

    def process(self, text):

        text = text.strip()

        if text == "":
            return "Input tidak boleh kosong"

        intent = self.engine.detect_intent(text)

        # ================= START =================

        if self.state == "START":

            self.state = "MENU"

            return """
Halo 👋

Selamat datang di Chatbot Kampanye Sosial

Menu:
1. Donasi
2. Info Kampanye
3. FAQ
4. Keluar

Ketik:
- donasi
- info
- faq
- keluar
"""

        # ================= MENU =================

        elif self.state == "MENU":

            if intent == "DONASI":

                self.state = "NAMA"

                return "Silakan masukkan nama anda"

            elif intent == "INFO":

                return """
📢 Daftar Kampanye:

1. Donasi Banjir
2. Donasi Pendidikan
3. Donasi Panti Asuhan
"""

            elif intent == "FAQ":

                return """
❓ FAQ

1. Cara donasi?
Ketik donasi lalu ikuti petunjuk

2. Pembayaran apa saja?
DANA, OVO, Transfer Bank
"""

            elif intent == "END":

                self.state = "END"

                return "Terima kasih telah menggunakan chatbot 😊"

            else:

                return "Menu tidak tersedia"

        # ================= INPUT NAMA =================

        elif self.state == "NAMA":

            self.nama = text

            self.state = "KAMPANYE"

            return """
Pilih kampanye:

1. Banjir
2. Pendidikan
3. Panti Asuhan
"""

        # ================= PILIH KAMPANYE =================

        elif self.state == "KAMPANYE":

            self.kampanye = text

            self.state = "NOMINAL"

            return """
Masukkan nominal donasi

Contoh:
50000
"""

        # ================= NOMINAL =================

        elif self.state == "NOMINAL":

            if not text.isdigit():
                return "Nominal harus angka"

            self.nominal = int(text)

            self.state = "METODE"

            return """
Pilih metode pembayaran:

1. DANA
2. OVO
3. Transfer Bank
"""

        # ================= METODE =================

        elif self.state == "METODE":

            self.metode = text

            self.state = "KONFIRMASI"

            return f"""
===== KONFIRMASI =====

Nama      : {self.nama}
Kampanye  : {self.kampanye}
Nominal   : Rp {self.nominal}
Metode    : {self.metode}

Transfer ke:
DANA : 08123456789

Ketik:
sudah
"""

        # ================= KONFIRMASI =================

        elif self.state == "KONFIRMASI":

            if text.lower() == "sudah":

                simpan_donasi(
                    self.nama,
                    self.kampanye,
                    self.nominal,
                    self.metode
                )

                self.state = "END"

                return f"""
❤️ Donasi berhasil

Terima kasih {self.nama}
telah berdonasi sebesar
Rp {self.nominal}
"""

            else:

                return "Ketik 'sudah' jika transfer selesai"

        # ================= END =================

        elif self.state == "END":

            return "Chat telah selesai"