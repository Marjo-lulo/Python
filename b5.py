#LineEdit
import sys
from PyQt5.QtWidgets import *

class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()
        self.setGeometry(200,200,400,400)
        self.li = QLineEdit(self)
        self.bt = QPushButton("Submit",self)
        self.initUI()

    def initUI(self):
        self.li.setGeometry(10,10,200,40)
        self.bt.setGeometry(210,10,100,40)
        self.li.setStyleSheet("font-size: 25px;""font-family: Arial;")
        self.bt.setStyleSheet("font-size: 25px;""font-family: Arial;")
        self.li.setPlaceholderText("Enter your name")
        self.bt.clicked.connect(self.su)

    def su(self):
        tx = self.li.text()
        print(f"Hello {tx}")

if __name__ == "__main__":

    app = QApplication(sys.argv)
    wi = MainWindow()
    wi.show()
    sys.exit(app.exec_())