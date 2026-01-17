from PyQt5.QtWidgets import (
    QTableWidget, QTableWidgetItem, QAbstractItemView
)
from PyQt5.QtCore import pyqtSignal

class ProcessTable(QTableWidget):
    process_selected = pyqtSignal(int)  # emits PID

    def __init__(self):
        super().__init__()
        self.setColumnCount(6)
        self.setHorizontalHeaderLabels(
            ["PID", "PPID", "Name", "CPU %", "RSS (KB)", "State"]
        )

        self.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.setSortingEnabled(True)

        self.cellClicked.connect(self.on_click)

    def update_processes(self, processes):
        self.setRowCount(len(processes))

        for row, p in enumerate(processes):
            self.setItem(row, 0, QTableWidgetItem(str(p.pid)))
            self.setItem(row, 1, QTableWidgetItem(str(p.ppid)))
            self.setItem(row, 2, QTableWidgetItem(p.name))
            self.setItem(row, 3, QTableWidgetItem(f"{p.cpu:.2f}"))
            self.setItem(row, 4, QTableWidgetItem(str(p.rss_kb)))
            self.setItem(row, 5, QTableWidgetItem(p.state))

    def on_click(self, row, col):
        pid_item = self.item(row, 0)
        if pid_item:
            self.process_selected.emit(int(pid_item.text()))

