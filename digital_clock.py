import sys

from PyQt5.QtCore import Qt, QTime, QTimer
from PyQt5.QtGui import QFont, QFontDatabase
from PyQt5.QtWidgets import QApplication, QLabel, QVBoxLayout, QWidget


class DigitalClock(QWidget):
    def __init__(self) -> None:
        super().__init__()
        self.time_label = QLabel(self)
        self.timer = QTimer(self)
        self.initUI()

    def initUI(self):
        self.setWindowTitle("DigitalClock")
        self.setGeometry(600, 400, 300, 100)

        vbox = QVBoxLayout()
        vbox.addWidget(self.time_label)
        self.setLayout(vbox)

        self.time_label.setAlignment(Qt.AlignCenter)

        self.time_label.setStyleSheet("font-size:90px;color:hsl(111,100%,50%);")
        self.setStyleSheet("background-color: black")

        font_id = QFontDatabase.addApplicationFont("DS-DIGIT.TTF")
        families = QFontDatabase.applicationFontFamilies(font_id)
        if families:
            my_font = QFont(families[0], 150)
            self.time_label.setFont(my_font)
        else:
            self.time_label.setFont(QFont("Monospace", 100))

        self.timer.timeout.connect(self.update_time)
        self.timer.start(1000)

        self.update_time()

    def update_time(self):
        current_time = QTime.currentTime().toString("hh:mm:ss AP")
        self.time_label.setText(current_time)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    clock = DigitalClock()
    clock.show()
    sys.exit(app.exec_())
