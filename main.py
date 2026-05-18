from PySide6.QtWidgets import QApplication
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from admin import create_admin_window
from operateri import (
    create_operateri_window,
    popuni_operatera_iz_reda,
    reset_operater_forme,
    snimi_operatera,
    obrisi_operatera,
)

app = QApplication([])

loader = QUiLoader()

# Globalne varijable za prozore
login_window = None
main_menu_window = None
admin_window = None
operatori_window = None


def login():
    user = window.txtUser.text()
    password = window.txtPass.text()

    print("Korisnik:", user)
    print("Lozinka:", password)

    # Jednostavna validacija (kasnije ćemo dodati pravu)
    if user == "admin" and password == "admin":
        print("Prijava uspješna!")
        otvori_glavni_meni()
    else:
        print("Pogrešni podaci!")


def otvori_glavni_meni():
    """Otvara glavni meni nakon uspješne prijave"""
    global main_menu_window

    # Sakrij login prozor
    window.hide()

    # Učitaj glavni meni
    ui_file = QFile("ui/glavni_meni.ui")
    ui_file.open(QFile.ReadOnly)

    main_menu_window = loader.load(ui_file)
    ui_file.close()

    # Poveži dugmad sa funkcijama
    if hasattr(main_menu_window, 'btnProdaja'):
        main_menu_window.btnProdaja.clicked.connect(lambda: print("Otvorena prodaja"))
    if hasattr(main_menu_window, 'btnPocetakDana'):
        main_menu_window.btnPocetakDana.clicked.connect(lambda: print("Otvoren početak dana"))
    if hasattr(main_menu_window, 'btnKrajDana'):
        main_menu_window.btnKrajDana.clicked.connect(lambda: print("Otvoren kraj dana"))
    if hasattr(main_menu_window, 'btnPresekStanja'):
        main_menu_window.btnPresekStanja.clicked.connect(lambda: print("Presek stanja  "))
    if hasattr(main_menu_window, 'btnAdministracija'):
        main_menu_window.btnAdministracija.clicked.connect(otvori_administraciju)
    if hasattr(main_menu_window, 'btnKrajrada'):
        main_menu_window.btnKrajrada.clicked.connect(zatvori_glavni_meni)
    if hasattr(main_menu_window, 'btnPrijavaKonobara'):
        main_menu_window.btnPrijavaKonobara.clicked.connect(lambda: print("Otvorena prijava konobara"))
  
    

    main_menu_window.show()


def otvori_administraciju():
    """Otvara administracijski meni"""
    global admin_window, main_menu_window

    if main_menu_window:
        main_menu_window.hide()

    admin_window = create_admin_window(loader, zatvori_administraciju, otvori_operatere)
    admin_window.show()


def otvori_operatere():
    """Otvara operatere iz administracije"""
    global operatori_window, admin_window

    if admin_window:
        admin_window.hide()

    operatori_window = create_operateri_window(loader, zatvori_operatere, zatvori_operatere)
    operatori_window.show()


def zatvori_operatere():
    """Zatvara operatere i vraća nazad u administraciju"""
    global operatori_window, admin_window

    if operatori_window:
        operatori_window.hide()

    if admin_window:
        admin_window.show()


def zatvori_administraciju():
    """Zatvara administracijski meni i vraća na glavni meni"""
    global admin_window, main_menu_window

    if admin_window:
        admin_window.hide()

    if main_menu_window:
        main_menu_window.show()


def zatvori_glavni_meni():
    """Zatvara glavni meni i vraća na login"""
    global main_menu_window

    if main_menu_window:
        main_menu_window.hide()

    # Prikaži login prozor
    window.show()


def saberi(a,b):
    return a + b
    

ui_file = QFile("ui/login.ui")
ui_file.open(QFile.ReadOnly)

window = loader.load(ui_file)

ui_file.close()

window.btnLogin.clicked.connect(login)

window.show()

app.exec()


