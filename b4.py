#RadioButton
import sys
from PyQt5.QtWidgets import *

class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()
        self.setGeometry(300,300,200,300)
        self.setWindowTitle("Marjo")
        self.ra = QRadioButton("Visa",self)
        self.ra1 = QRadioButton("Mastercard",self)
        self.ra2 = QRadioButton("Gift Card",self)
        self.ra3 = QRadioButton("In-Store",self)
        self.ra4 = QRadioButton("Online",self)
        self.bt1 = QButtonGroup(self)
        self.bt2 = QButtonGroup(self)
        self.initUI()

    def initUI(self):
        self.ra.setGeometry(0,0,200,50)
        self.ra1.setGeometry(0,50,200,50)
        self.ra2.setGeometry(0,100,200,50)
        self.ra3.setGeometry(0,150,200,50)
        self.ra4.setGeometry(0,200,200,50)

        self.setStyleSheet("QRadioButton{"
                           "font-size: 30px;"
                           "font-family: Arial;"
                           "padding: 10px;"
                           "}")

        self.bt1.addButton(self.ra1)
        self.bt1.addButton(self.ra)
        self.bt1.addButton(self.ra2)
        self.bt2.addButton(self.ra3)
        self.bt2.addButton(self.ra4)

        self.ra.toggled.connect(self.rd)
        self.ra1.toggled.connect(self.rd)
        self.ra2.toggled.connect(self.rd)
        self.ra3.toggled.connect(self.rd)
        self.ra4.toggled.connect(self.rd)

    def rd(self):
       rab = self.sender()
       if rab.isChecked():
           print(f"{rab.text()} is selected")

if __name__ == "__main__":
    app =QApplication(sys.argv)
    wi = MainWindow()
    wi.show()
    sys.exit(app.exec_())