#checkBox
import sys
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *

class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()
        self.setGeometry(300, 300, 400, 150)
        self.checkbox = QCheckBox("Do you like food?", self)
        self.initUI()

    def initUI(self):
        self.checkbox.setGeometry(10,0,300,100)
        self.checkbox.setStyleSheet("font-size: 30px;"
                                    "font-family: Arial;")
        self.checkbox.stateChanged.connect(self.ch)


    def ch(self,state):
        if state == Qt.Checked:
            print("You like food")
        else:
            print("You don't like food")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    wi = MainWindow()
    wi.show()
    sys.exit(app.exec_())

