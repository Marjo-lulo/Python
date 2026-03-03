import sys
from PyQt5.QtWidgets import *

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.bt = QPushButton(".1")
        self.bt1= QPushButton(".2")
        self.bt2= QPushButton(".3")
        self.initUI()

    def initUI(self):
        ce = QWidget()
        self.setCentralWidget(ce)

        hb = QHBoxLayout()
        hb.addWidget(self.bt)
        hb.addWidget(self.bt1)
        hb.addWidget(self.bt2)

        ce.setLayout(hb)

        self.bt.setObjectName("bt")
        self.bt1.setObjectName("bt1")
        self.bt2.setObjectName("bt2")

        self.setStyleSheet("""
             QPushButton{
                 font-size: 30px;
                 font-family: Arial;
                 padding: 10px 75px;
                 margin: 25px;
                 border: 2px solid;
                 border-radius: 15px;
             }
             QPushButton#bt:hover{
                background-color: red;
             }
             QPushButton#bt1:hover{
                background-color: blue;
             }
             QPushButton#bt2:hover{
                background-color: green;
             }
        """)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    wi = MainWindow()
    wi.show()
    sys.exit(app.exec_())