from PySide6.QtCore import QFile


def create_admin_window(loader, on_back, on_operateri):
    ui_file = QFile("ui/admin.ui")
    ui_file.open(QFile.ReadOnly)

    admin_window = loader.load(ui_file)
    ui_file.close()

    if hasattr(admin_window, 'btnIzlaz'):
        admin_window.btnIzlaz.clicked.connect(on_back)
    if hasattr(admin_window, 'btnKonobari'):
        admin_window.btnKonobari.clicked.connect(on_operateri)

    return admin_window
