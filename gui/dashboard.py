PRED_FILE = "prediction.json"


import sys
import json
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QListWidget
from PyQt6.QtCore import QTimer

DATA_FILE = "../system_engine/system_data.json"

class Dashboard(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("AI System Intelligence Dashboard")
        self.setGeometry(100, 100, 500, 400)

        layout = QVBoxLayout()

        self.cpu_label = QLabel("CPU Info: Loading...")
        self.mem_label = QLabel("Memory Info: Loading...")
        self.proc_list = QListWidget()

        layout.addWidget(self.cpu_label)
        layout.addWidget(self.mem_label)
        layout.addWidget(QLabel("Top Processes"))
        layout.addWidget(self.proc_list)

        self.setLayout(layout)

        self.timer = QTimer()
        self.timer.timeout.connect(self.refresh)
        self.timer.start(2000)
        self.alert_label = QLabel("AI Status: Unknown")
        layout.insertWidget(0, self.alert_label)


    def refresh(self):
        try:
            with open(DATA_FILE) as f:
                data = json.load(f)

            self.cpu_label.setText("CPU: " + data["cpu_info"])
            self.mem_label.setText("Memory: " + data["memory_info"])

            self.proc_list.clear()
            for line in data["top_processes"].split("\n"):
                self.proc_list.addItem(line)

            try:
                with open(PRED_FILE) as f:
                    pred = json.load(f)["prediction"]

                if pred == 1:
                    self.alert_label.setText("AI Status: HIGH LOAD RISK")
                    self.alert_label.setStyleSheet("color: red; font-weight: bold;")
                else:
                    self.alert_label.setText("AI Status: System Normal")
                    self.alert_label.setStyleSheet("color: green; font-weight: bold;")
            except:
                pass

        except:
            pass


app = QApplication(sys.argv)
window = Dashboard()
window.show()
sys.exit(app.exec())
