from PySide6.QtWidgets import QApplication, QTableWidgetItem
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
import psycopg2

app = QApplication([])

loader = QUiLoader()

# Konfiguracija baze podataka
DB_CONFIG = {
    'host': 'localhost',
    'port': '5432',
    'database': 'caffe_pos',
    'user': 'postgres',
    'password': 'Dared79m.'
}


def ucitaj_operatere_u_tabelu(table_widget):
    """Učitava operatere iz PostgreSQL baze i popunjava QTableWidget"""
    try:
        # Konekcija na bazu
        conn = psycopg2.connect(**DB_CONFIG)
        cursor = conn.cursor()
        
        # Učitaj podatke iz tabele
        cursor.execute("SELECT * FROM operater")
        rows = cursor.fetchall()
        
        # Dobij imena kolona
        column_names = [desc[0] for desc in cursor.description]
        
        # Postavi broj kolona
        table_widget.setColumnCount(len(column_names))
        table_widget.setHorizontalHeaderLabels(column_names)
        
        # Popuni tabelu sa podacima
        table_widget.setRowCount(len(rows))
        for row_idx, row_data in enumerate(rows):
            for col_idx, value in enumerate(row_data):
                table_widget.setItem(row_idx, col_idx, QTableWidgetItem(str(value)))
        
        cursor.close()
        conn.close()
        
        print(f"Učitano {len(rows)} operatera")
        
    except psycopg2.Error as e:
        print(f"Greška pri konekciji na bazu: {e}")
        table_widget.setItem(0, 0, QTableWidgetItem(f"Greška: {e}"))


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

    ui_file = QFile("ui/admin.ui")
    ui_file.open(QFile.ReadOnly)

    admin_window = loader.load(ui_file)
    ui_file.close()

    if hasattr(admin_window, 'btnIzlaz'):
        admin_window.btnIzlaz.clicked.connect(zatvori_administraciju)
    if hasattr(admin_window, 'btnKonobari'):
        admin_window.btnKonobari.clicked.connect(otvori_operatere)

    admin_window.show()


def otvori_operatere():
    """Otvara operatere iz administracije"""
    global operatori_window, admin_window

    if admin_window:
        admin_window.hide()

    ui_file = QFile("ui/operateri.ui")
    ui_file.open(QFile.ReadOnly)

    operatori_window = loader.load(ui_file)
    ui_file.close()

    if hasattr(operatori_window, 'btnBack'):
        operatori_window.btnBack.clicked.connect(zatvori_operatere)
    
    # Učitaj podatke u tabelu
    if hasattr(operatori_window, 'tblOperateri'):
        ucitaj_operatere_u_tabelu(operatori_window.tblOperateri)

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


