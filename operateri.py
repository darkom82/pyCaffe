from PySide6.QtWidgets import QTableWidgetItem, QMessageBox
from PySide6.QtCore import QFile, QEvent, QObject
from db import fetch_operateri, save_operater, delete_operater


class _CloseEventFilter(QObject):
    def __init__(self, callback):
        super().__init__()
        self.callback = callback

    def eventFilter(self, obj, event):
        if event.type() == QEvent.Close:
            if self.callback:
                self.callback()
        return False


def create_operateri_window(loader, on_back, on_close=None):
    ui_file = QFile("ui/operateri.ui")
    ui_file.open(QFile.ReadOnly)

    operatori_window = loader.load(ui_file)
    ui_file.close()

    if hasattr(operatori_window, 'btnBack'):
        operatori_window.btnBack.clicked.connect(on_back)
    if hasattr(operatori_window, 'btnNovi'):
        operatori_window.btnNovi.clicked.connect(lambda: reset_operater_forme(operatori_window))
    if hasattr(operatori_window, 'btnSnimi'):
        operatori_window.btnSnimi.clicked.connect(lambda: snimi_operatera(operatori_window))
    if hasattr(operatori_window, 'btnObrisi'):
        operatori_window.btnObrisi.clicked.connect(lambda: obrisi_operatera(operatori_window))

    if on_close is None:
        on_close = on_back

    close_filter = _CloseEventFilter(on_close)
    operatori_window.installEventFilter(close_filter)
    operatori_window._close_event_filter = close_filter

    if hasattr(operatori_window, 'tblOperateri'):
        ucitaj_operatere_u_tabelu(operatori_window.tblOperateri)
        operatori_window.tblOperateri.cellClicked.connect(
            lambda row, col: popuni_operatera_iz_reda(operatori_window, operatori_window.tblOperateri.operateri_rows[row])
        )

    return operatori_window


def ucitaj_operatere_u_tabelu(table_widget):
    rows = fetch_operateri()
    visible_columns = ["ID", "Kratko ime", "Ime i prezime", "Nivo"]

    table_widget.operateri_rows = rows
    table_widget.setColumnCount(len(visible_columns))
    table_widget.setHorizontalHeaderLabels(visible_columns)
    table_widget.setRowCount(len(rows))

    for row_idx, row_data in enumerate(rows):
        visible_values = [row_data[0], row_data[1], row_data[3], row_data[5]]
        for col_idx, value in enumerate(visible_values):
            table_widget.setItem(row_idx, col_idx, QTableWidgetItem(str(value)))


def popuni_operatera_iz_reda(window, row_data):
    if not window:
        return

    operater_id, kratko_ime, lozinka, ime_prezime, aktivan, nivo = row_data

    window.spnRedniBroj.setValue(operater_id)
    window.txtKratkoIme.setText(str(kratko_ime or ""))
    window.txtLozinka.setText(str(lozinka or ""))

    ime_prezime = str(ime_prezime or "")
    ime_delovi = ime_prezime.split(" ", 1)
    window.txtIme.setText(ime_delovi[0] if len(ime_delovi) > 0 else "")
    window.txtPrezime.setText(ime_delovi[1] if len(ime_delovi) > 1 else "")

    window.chkAktivan.setChecked(bool(aktivan))

    nivo_text = str(nivo)
    if hasattr(window, 'cmbNivo'):
        for index in range(window.cmbNivo.count()):
            if window.cmbNivo.itemText(index).startswith(nivo_text + " "):
                window.cmbNivo.setCurrentIndex(index)
                break


def ucitaj_operater_formu(window):
    if not window:
        return None

    redni_broj = window.spnRedniBroj.value()
    kratko_ime = window.txtKratkoIme.text().strip()
    lozinka = window.txtLozinka.text().strip()
    ime = window.txtIme.text().strip()
    prezime = window.txtPrezime.text().strip()
    ime_prezime = " ".join(x for x in (ime, prezime) if x)
    aktivan = window.chkAktivan.isChecked()
    nivo_text = window.cmbNivo.currentText() if hasattr(window, 'cmbNivo') else "1"

    try:
        nivo = int(nivo_text.split(" ", 1)[0])
    except (ValueError, IndexError):
        nivo = 1

    return {
        'operater_id': redni_broj,
        'kratko_ime': kratko_ime,
        'lozinka': lozinka,
        'ime_prezime': ime_prezime,
        'aktivan': aktivan,
        'nivo': nivo,
    }


def reset_operater_forme(window):
    if not window:
        return

    window.spnRedniBroj.setValue(0)
    window.txtKratkoIme.clear()
    window.txtLozinka.clear()
    window.txtIme.clear()
    window.txtPrezime.clear()
    window.chkAktivan.setChecked(True)
    if hasattr(window, 'cmbNivo'):
        window.cmbNivo.setCurrentIndex(0)


def snimi_operatera(window):
    if not window:
        return

    data = ucitaj_operater_formu(window)
    if data is None:
        return

    save_operater(data)

    if hasattr(window, 'tblOperateri'):
        ucitaj_operatere_u_tabelu(window.tblOperateri)


def obrisi_operatera(window):
    if not window:
        return

    data = ucitaj_operater_formu(window)
    if data is None or data['operater_id'] <= 0:
        print("Nije izabran operater za brisanje.")
        return

    answer = QMessageBox.question(
        window,
        "Potvrda brisanja operatera",
        "Da li sigurno želiš da obrišeš ovog operatera?",
        QMessageBox.Yes | QMessageBox.No,
        QMessageBox.No,
    )

    if answer != QMessageBox.Yes:
        return

    delete_operater(data['operater_id'])
    reset_operater_forme(window)

    if hasattr(window, 'tblOperateri'):
        ucitaj_operatere_u_tabelu(window.tblOperateri)
