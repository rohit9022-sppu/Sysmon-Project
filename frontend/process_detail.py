from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QLabel,
    QGroupBox, QPushButton, QHBoxLayout,
    QMessageBox
)

from socket_client import send_command


class ProcessDetail(QWidget):
    def __init__(self):
        super().__init__()

        self.current_pid = None

        layout = QVBoxLayout()

        #  INFO BOX 
        self.info_box = QGroupBox("Process Information")
        info_layout = QVBoxLayout()

        self.info_label = QLabel("Select a process from the list")
        self.info_label.setWordWrap(True)

        info_layout.addWidget(self.info_label)
        self.info_box.setLayout(info_layout)

        #  ACTION BUTTONS 
        action_box = QGroupBox("Actions")
        action_layout = QHBoxLayout()

        self.kill_btn = QPushButton("Kill")
        self.stop_btn = QPushButton("Stop")
        self.resume_btn = QPushButton("Resume")

        # disabled until a process is selected
        for btn in (self.kill_btn, self.stop_btn, self.resume_btn):
            btn.setEnabled(False)

        action_layout.addWidget(self.kill_btn)
        action_layout.addWidget(self.stop_btn)
        action_layout.addWidget(self.resume_btn)
        action_box.setLayout(action_layout)

        layout.addWidget(self.info_box)
        layout.addWidget(action_box)
        layout.addStretch()

        self.setLayout(layout)

        # BUTTON WIRING 
        self.kill_btn.clicked.connect(self.kill_process)
        self.stop_btn.clicked.connect(self.stop_process)
        self.resume_btn.clicked.connect(self.resume_process)

    # UPDATE PANEL WHEN A PROCESS IS SELECTED
    def set_process(self, process, parent_name, children):
        self.current_pid = process.pid

        info = (
            f"<b>Name:</b> {process.name}<br>"
            f"<b>PID:</b> {process.pid}<br>"
            f"<b>PPID:</b> {process.ppid}<br>"
            f"<b>State:</b> {process.state}<br><br>"
            f"<b>CPU:</b> {process.cpu:.2f}%<br>"
            f"<b>Memory:</b> {process.rss_kb} KB<br><br>"
            f"<b>Parent:</b> {parent_name}<br>"
            f"<b>Children:</b> "
            f"{', '.join(children) if children else 'None'}"
        )

        self.info_label.setText(info)

        # enable actions
        self.kill_btn.setEnabled(True)
        self.stop_btn.setEnabled(True)
        self.resume_btn.setEnabled(True)

    # ACTION HANDLERS
    def kill_process(self):
        self._send_action("KILL")

    def stop_process(self):
        self._send_action("STOP")

    def resume_process(self):
        self._send_action("RESUME")

    def _send_action(self, action):
        if self.current_pid is None:
            return

        response = send_command(f"{action} {self.current_pid}")

        QMessageBox.information(
            self,
            "Process Action",
            f"{action} result: {response}"
        )

