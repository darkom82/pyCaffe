from PySide6.QtWidgets import QApplication
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile

app = QApplication([])

loader = QUiLoader()


def login():
    user = window.txtUser.text()
    password = window.txtPass.text()

    print("Korisnik:", user)
    print("Lozinka:", password)

def saberi(a,b):
    return a + b
    

ui_file = QFile("ui/login.ui")
ui_file.open(QFile.ReadOnly)

window = loader.load(ui_file)

ui_file.close()

window.btnLogin.clicked.connect(login)

window.show()

app.exec()