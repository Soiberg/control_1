print("ui_history REAL FILE LOADED")
from PyQt6.QtWidgets import QWidget, QTableWidget, QTableWidgetItem, QPushButton, QMessageBox
from Data import Database

class HistoryWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.db = Database()
        self.setWindowTitle("История")
        self.setFixedSize(700, 400)

        self.table = QTableWidget(self)
        self.table.setGeometry(10, 10, 680, 330)
        self.table.setColumnCount(8)
        self.table.setHorizontalHeaderLabels([
            "ID", "Энергия", "Стресс", "Сон", "Тревога", "Позитив", "Настроение", "Дата"
        ])

        self.btn = QPushButton("Удалить", self)
        self.btn.setGeometry(250, 350, 200, 40)
        self.btn.clicked.connect(self.delete)

        self.load()

    def load(self):
        data = self.db.get_all()
        self.table.setRowCount(len(data))
        for r, row in enumerate(data):
            for c, val in enumerate(row):
                self.table.setItem(r, c, QTableWidgetItem(str(val)))

    def delete(self):
        row = self.table.currentRow()
        if row == -1:
            return
        entry_id = int(self.table.item(row, 0).text())
        if QMessageBox.question(self, "Удалить", "Удалить запись?") == QMessageBox.StandardButton.Yes:
            self.db.delete(entry_id)
            self.load()
