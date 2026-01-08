from PyQt6.QtWidgets import QWidget, QLabel, QPushButton, QSlider
from PyQt6.QtCore import Qt
from logic import calculate_mood
from Data import Database

class QuestionsWindow(QWidget):
    def __init__(self, parent=None):
        super().__init__()
        self.parent = parent
        self.db = Database()
        self.setWindowTitle("Опрос")
        self.setFixedSize(400, 400)

        self.energy = self.slider("Энергия", 20)
        self.stress = self.slider("Стресс", 80)
        self.sleep = self.slider("Сон", 140)
        self.anxiety = self.slider("Тревога", 200)
        self.positive = self.slider("Позитив", 260)

        self.btn = QPushButton("Получить результат", self)
        self.btn.setGeometry(100, 320, 200, 40)
        self.btn.clicked.connect(self.finish)

    def slider(self, text, y):
        QLabel(text, self).setGeometry(20, y, 200, 20)
        s = QSlider(Qt.Orientation.Horizontal, self)
        s.setGeometry(20, y + 20, 360, 20)
        s.setRange(1, 10)
        return s

    def finish(self):
        data = (
            self.energy.value(),
            self.stress.value(),
            self.sleep.value(),
            self.anxiety.value(),
            self.positive.value()
        )
        mood = calculate_mood(*data)
        self.db.add_entry((*data, mood))
        if self.parent:
            self.parent.set_mood(mood)
        self.close()