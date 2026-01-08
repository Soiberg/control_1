print("ui_stats REAL FILE LOADED")

from PyQt6.QtWidgets import QWidget, QLabel
from Data import Database

class StatsWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.db = Database()
        self.setWindowTitle("Статистика")
        self.setFixedSize(400, 300)

        data = self.db.get_all()
        moods = [row[6] for row in data]

        stats = {
            "Радость": moods.count("Радость"),
            "Спокойствие": moods.count("Спокойствие"),
            "Грусть": moods.count("Грусть"),
            "Усталость": moods.count("Усталость"),
            "Тревога": moods.count("Тревога")
        }

        text = "\n".join([f"{k}: {v}" for k, v in stats.items()])

        self.label = QLabel(text, self)
        self.label.setGeometry(20, 20, 360, 260)
