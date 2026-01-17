import pyqtgraph as pg
from PyQt5.QtWidgets import QWidget, QHBoxLayout
from collections import deque

class SystemDashboard(QWidget):
    def __init__(self):
        super().__init__()

        self.cpu_history = deque(maxlen=60)
        self.mem_history = deque(maxlen=60)

        layout = QHBoxLayout()

        # CPU graph
        self.cpu_plot = pg.PlotWidget(title="CPU Usage (%)")
        self.cpu_curve = self.cpu_plot.plot(pen='y')
        layout.addWidget(self.cpu_plot)

        # Memory graph
        self.mem_plot = pg.PlotWidget(title="Memory Usage (MB)")
        self.mem_curve = self.mem_plot.plot(pen='c')
        layout.addWidget(self.mem_plot)

        self.setLayout(layout)

    # updation of process data 
    def update(self, processes):
        total_cpu = sum(p["cpu"] for p in processes)
        total_mem = sum(p["rss_kb"] for p in processes) / 1024

        self.cpu_history.append(total_cpu)
        self.mem_history.append(total_mem)

        self.cpu_curve.setData(list(self.cpu_history))
        self.mem_curve.setData(list(self.mem_history))

