import sys
import time

from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtWidgets import (
    QApplication,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class Stopwatch(QWidget):
    def __init__(self) -> None:
        super().__init__()
        self.elapsed_seconds = 0.0
        self.start_timestamp = None
        self.time_label = QLabel("00:00:00.00", self)
        self.start_button = QPushButton("Start", self)
        self.stop_button = QPushButton("Stop", self)
        self.reset_button = QPushButton("Reset", self)
        self.timer = QTimer(self)
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Stopwatch")

        vbox = QVBoxLayout()
        vbox.addWidget(self.time_label)

        self.setLayout(vbox)

        self.time_label.setAlignment(Qt.AlignCenter)

        hbox = QHBoxLayout()
        hbox.addWidget(self.start_button)
        hbox.addWidget(self.stop_button)
        hbox.addWidget(self.reset_button)

        vbox.addLayout(hbox)

        self.setStyleSheet("""
            QPushButton, QLabel {
                padding: 20px;
                font-weight: bold;
                font-family: calibri, sans-serif;
            }
            QPushButton{
                font-size: 50px;
            }
            QLabel{
                font-size: 120px;
                background-color: hsl(200, 100%, 85%);
                border-radius: 20px;
            }
        """)

        self.start_button.clicked.connect(self.start)
        self.stop_button.clicked.connect(self.stop)
        self.reset_button.clicked.connect(self.reset)
        self.timer.timeout.connect(self.update_display)

    def start(self):
        if not self.timer.isActive():
            self.start_timestamp = time.monotonic() - self.elapsed_seconds
            self.timer.start(10)

    def stop(self):
        if self.timer.isActive() and self.start_timestamp is not None:
            self.elapsed_seconds = time.monotonic() - self.start_timestamp
        self.timer.stop()

    def reset(self):
        self.timer.stop()
        self.elapsed_seconds = 0.0
        self.start_timestamp = None
        self.time_label.setText(self.format_time(0.0))

    def format_time(self, total_seconds: float) -> str:
        total_centiseconds = int(total_seconds * 100)
        centiseconds = total_centiseconds % 100
        total_secs = total_centiseconds // 100
        seconds = total_secs % 60
        minutes = (total_secs // 60) % 60
        hours = total_secs // 3600
        return f"{hours:02}:{minutes:02}:{seconds:02}.{centiseconds:02}"

    def update_display(self):
        if self.start_timestamp is not None:
            self.elapsed_seconds = time.monotonic() - self.start_timestamp
        self.time_label.setText(self.format_time(self.elapsed_seconds))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    stopwatch = Stopwatch()
    stopwatch.show()
    sys.exit(app.exec_())
