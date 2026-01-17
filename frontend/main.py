import sys
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QVBoxLayout, QHBoxLayout
)
from PyQt5.QtCore import QTimer

from socket_client import fetch_data
from dashboard import SystemDashboard
from process_table import ProcessTable
from process_detail import ProcessDetail
from models import Process


class SysMon(QMainWindow):
    def __init__(self): # initilization of all components 
        super().__init__()

        self.setWindowTitle("SysMon — Advanced Process Monitor")
        self.resize(1300, 750)

        # UI COMPONENTS 
        self.dashboard = SystemDashboard()
        self.proc_table = ProcessTable()
        self.info_panel = ProcessDetail()

        #  INTERNAL STATE
        self.process_map = {}    # pid -> Process
        self.children_map = {}   # ppid -> child pids

        #  LAYOUT
        central = QWidget()
        main_layout = QVBoxLayout()

        # top: system dashboard
        main_layout.addWidget(self.dashboard)

        content_layout = QHBoxLayout()
        content_layout.addWidget(self.proc_table)
        content_layout.addWidget(self.info_panel)
        content_layout.setStretch(0, 3)  # process list
        content_layout.setStretch(1, 1)  # info panel

        main_layout.addLayout(content_layout)
        central.setLayout(main_layout)
        self.setCentralWidget(central)

        # SIGNALS 
        self.proc_table.process_selected.connect(self.on_process_selected)

        #  TIMER
        self.timer = QTimer()
        self.timer.timeout.connect(self.refresh)
        self.timer.start(2000)  # 2 seconds

        self.refresh()

    # refresh to get new details about the  process 
    def refresh(self):
        data = fetch_data()
        processes = [Process(p) for p in data["processes"]]

        # build pid -> process map
        self.process_map = {p.pid: p for p in processes}

        # build parent -> children map
        self.children_map = {}
        for p in processes:
            self.children_map.setdefault(p.ppid, []).append(p.pid)

        # update UI components
        self.dashboard.update(data["processes"])
        self.proc_table.update_processes(processes)


    def on_process_selected(self, pid):
        process = self.process_map.get(pid)
        if not process:
            return

        parent = self.process_map.get(process.ppid)
        parent_name = parent.name if parent else "None"

        children = [
            self.process_map[c].name
            for c in self.children_map.get(pid, [])
            if c in self.process_map
        ]

        self.info_panel.set_process(process, parent_name, children)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = SysMon()
    win.show()
    sys.exit(app.exec_())

