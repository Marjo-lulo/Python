import sys
from PyQt5.QtWidgets import (QApplication, QMainWindow, QLabel,
QPushButton)
from PyQt5.QtGui import QPixmap
from PyQt5.QtGui import QIcon
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.btn = QPushButton("Enter",self)
        self.setWindowTitle("Marjo")
        self.setGeometry(300, 300, 384, 400)
        self.setWindowIcon(QIcon("xh.jpeg"))
        la = QLabel("Hello",self)
        la.setFont(QFont("Arial",30))
        la.setGeometry(0,0,500,100)
        la.setStyleSheet("color: lightblue;"
                         "background-color: black;"
                         "font: bold ;"
                         )
        la.setAlignment(Qt.AlignLeft | Qt.AlignBottom)
        lb = QLabel(self)
        lb.setGeometry(0,90,500,149)
        pi = QPixmap("xh.jpeg")
        lb.setPixmap(pi)
        self.il()

    def il(self):
        self.btn.setGeometry(150,230,100,70)
        self.btn.setStyleSheet("font-size: 30px;""color: RoyalBlue;"
                          "background-color: black;")
        self.btn.clicked.connect(self.click)

    def click(self):
        print("Button pressed!")
        self.btn.setText("Clicked!")
        self.btn.setDisabled(True)

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()