from pathlib import Path

from form_settings import Ui_MainWindow
from PyQt6.QtWidgets import QApplication, QMainWindow, QMessageBox

class Window(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.file_read()
        self.pushButton.setStyleSheet("color: red; background-color: #4CAF50; font-size: 12pt;") # border-radius: 5px;
        self.lineEdit.setStyleSheet("border-radius: 5px; border: 1px solid gray;")
        self.lineEdit_2.setStyleSheet("border-radius: 5px; border: 1px solid gray;")
        self.lineEdit_3.setStyleSheet("border-radius: 5px; border: 1px solid gray;")
        self.spinBox.setStyleSheet("border-radius: 5px; border: 1px solid gray;")


        style_func = self.lineEdit.setStyleSheet
        style_func_2 = self.lineEdit_2.setStyleSheet

        if style_func is not None:
            style_func("border-radius: 5px; border: 1px solid gray;")

        if style_func_2 is not None:
            style_func_2("border-radius: 5px; border: 1px solid gray;")    
  
        self.lineEdit.textChanged.connect(style_func)
        self.lineEdit_2.textChanged.connect(style_func_2)

        self.pushButton.clicked.connect(self.file_save) 

    def validation(self):
        result = True
        if len(self.lineEdit.text()) == 0:
            self.lineEdit.setStyleSheet("border-radius: 5px; border: 2px solid red;")
            result = False
        if len(self.lineEdit_2.text()) == 0:
            self.lineEdit_2.setStyleSheet("border-radius: 5px; border: 2px solid red;")
            result = False
                
        return result
    
    def file_save(self):  # Сохранение настроек в файл
        msg_box = QMessageBox()
        if self.validation():
            ini_list = [f"{self.lineEdit.text().strip()}\n", f"{self.lineEdit_2.text().strip()}\n", f"{self.lineEdit_3.text().strip()}\n", f"{self.spinBox.value()}"]
            #print(ini_list)
            with open('path.ini', 'w', encoding='utf-8') as file:
                file.writelines(ini_list)
            
            msg_box.information(None, "ОК!", "Файл настроек успешно сохранен!") 
            #msg_box.exec()
        else:
            msg_box.warning(None, "Ошибка!", "Заполните поле(я)") 

    def file_read(self):  # Чтение настроек из файла
        if Path('path.ini').exists():
            try:
                with open('path.ini', 'r', encoding='utf-8') as file:
                    lines = file.readlines()
                    self.lineEdit.setText(lines[0].strip())
                    self.lineEdit_2.setText(lines[1].strip())
                    self.lineEdit_3.setText(lines[2].strip())
                    self.spinBox.setValue(int(lines[3].strip()))
            except (ValueError, IndexError):
                pass
        return None

app = QApplication([])
window = Window()
window.show()
app.exec()