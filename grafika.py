from form_settings import Ui_MainWindow
from PyQt6.QtWidgets import QApplication, QMainWindow

class Window(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.pushButton.setStyleSheet("color: red; background-color: #4CAF50; font-size: 12pt;") # border-radius: 5px;
        self.lineEdit.setStyleSheet("border-radius: 5px; border: 1px solid gray;")
        self.lineEdit.setText("\\\\192.168.42.83\\Обмен")
        self.lineEdit_2.setStyleSheet("border-radius: 5px; border: 1px solid gray;")
        self.lineEdit_2.setText("E:\\обмен")
        self.lineEdit_3.setStyleSheet("border-radius: 5px; border: 1px solid gray;")
        self.lineEdit_3.setText(".sys,КАССА Аня ")
        self.spinBox.setValue(90)
        self.pushButton.clicked.connect(self.clickHandler)

    def clickHandler(self):
        print("Clicked!")    

app = QApplication([])
window = Window()
window.show()
app.exec()