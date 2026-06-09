import re

class Engine:

    def __init__(self):

        self.pattern_donasi = r"(donasi|sumbang|bantu)"
        self.pattern_info = r"(info|kampanye|informasi)"
        self.pattern_faq = r"(faq|bantuan|cara)"
        self.pattern_keluar = r"(keluar|bye|selesai)"

    def detect_intent(self, text):

        text = text.lower()

        if re.search(self.pattern_donasi, text):
            return "DONASI"

        elif re.search(self.pattern_info, text):
            return "INFO"

        elif re.search(self.pattern_faq, text):
            return "FAQ"

        elif re.search(self.pattern_keluar, text):
            return "END"

        else:
            return "UNKNOWN"