from PyQt6.QtWidgets import QMainWindow, QPushButton, QLabel, QFileDialog, QMessageBox
from PyQt6.QtGui import QPixmap
from Data import Database
from ui_questions import QuestionsWindow
from ui_history import HistoryWindow
from ui_stats import StatsWindow
from logic import mood_image

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.db = Database()
        self.setWindowTitle("MoodTracker")
        self.setFixedSize(400, 380)

        self.label = QLabel("Последнее настроение: —", self)
        self.label.setGeometry(50, 10, 300, 30)

        self.image = QLabel(self)
        self.image.setGeometry(150, 40, 100, 100)
        self.image.setScaledContents(True)

        self.btn_test = QPushButton("Пройти опрос", self)
        self.btn_test.setGeometry(100, 150, 200, 40)
        self.btn_test.clicked.connect(self.open_questions)

        self.btn_history = QPushButton("История", self)
        self.btn_history.setGeometry(100, 200, 200, 40)
        self.btn_history.clicked.connect(self.open_history)

        self.btn_stats = QPushButton("Статистика", self)
        self.btn_stats.setGeometry(100, 250, 200, 40)
        self.btn_stats.clicked.connect(self.open_stats)

        self.btn_export = QPushButton("Экспорт CSV", self)
        self.btn_export.setGeometry(100, 300, 200, 30)
        self.btn_export.clicked.connect(self.export_data)

        self.btn_import = QPushButton("Импорт CSV", self)
        self.btn_import.setGeometry(100, 335, 200, 30)
        self.btn_import.clicked.connect(self.import_data)

    def set_mood(self, mood):
        self.label.setText(f"Последнее настроение: {mood}")
        path = mood_image(mood)
        if path:
            self.image.setPixmap(QPixmap(path))

    def open_questions(self):
        self.q = QuestionsWindow(self)
        self.q.show()

    def open_history(self):
        self.h = HistoryWindow()
        self.h.show()

    def open_stats(self):
        self.s = StatsWindow()
        self.s.show()

    def export_data(self):
        path, _ = QFileDialog.getSaveFileName(self, "Экспорт", "", "CSV (*.csv)")
        if not path:
            return
        from file_manager import export_csv
        export_csv(path, self.db.get_all())
        QMessageBox.information(self, "Готово", "Экспорт выполнен")

    def import_data(self):
        path, _ = QFileDialog.getOpenFileName(self, "Импорт", "", "CSV (*.csv)")
        if not path:
            return
        from file_manager import import_csv
        rows = import_csv(path)
        for r in rows:
            self.db.add_entry_full(r)
        QMessageBox.information(self, "Готово", "Импорт выполнен")
