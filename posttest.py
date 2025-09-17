class Main:
    def main(self):
        pass

    def uiLogin(self):
        pass

    def uiMenu(self):
        pass

    def uiHitungPembayaran(self):
        pass

    def uiCetakStruk(self):
        pass


class HitungPembayaran:
    def __init__(self, idMenu, namaMenu, harga, jumlah, totalHarga):
        pass

    def insertPembayaran(self):
        pass

    def updatePembayaran(self):
        pass

    def deleteDataPembayaran(self):
        pass

    def cariDataPembayaranByIdMenu(self):
        pass


class PembayaranTunai(HitungPembayaran):
    def hitungTotalHarga(self):
        pass


class PembayaranByCard(HitungPembayaran):
    def hitungTotalHarga(self):
        pass


class TabelHitungPembayaran:
    def __init__(self, idMenu, namaMenu, harga, jumlah, totalHarga):
        pass

    def setIdMenu(self):
        pass

    def getIdMenu(self):
        pass

    def setNamaMenu(self):
        pass

    def getNamaMenu(self):
        pass

    def setHarga(self):
        pass

    def getHarga(self):
        pass

    def setJumlah(self):
        pass

    def getJumlah(self):
        pass

    def setTotalHarga(self):
        pass

    def getTotalHarga(self):
        pass


class TabelPembayaranByCard:
    def __init__(self, idCard, jenisCard, namaBank, totalHarga):
        pass

    def setIdCard(self):
        pass

    def getIdCard(self):
        pass

    def setJenisCard(self):
        pass

    def getJenisCard(self):
        pass

    def setNamaBank(self):
        pass

    def getNamaBank(self):
        pass

    def setTotalHarga(self):
        pass

    def getTotalHarga(self):
        pass


class CetakStruk:
    def cetakStruk(self):
        pass


class TeksStruk:
    def __init__(self, noStruk, totalHarga):
        pass


class LoginKasir:
    def __init__(self, username, password):
        pass

    def validasiLogin(self):
        pass

    def logout(self):
        pass


class KoneksiDatabase:
    def __init__(self, host, database, userName, password):
        pass

    def membukaKoneksi(self):
        pass

    def eksekusiQuerySelect(self):
        pass

    def eksekusiQueryInsert(self):
        pass

    def eksekusiQueryUpdate(self):
        pass

    def eksekusiQueryDelete(self):
        pass

    def tutupKoneksi(self):
        pass

mainApp = Main()
hitung1 = HitungPembayaran("M01", "Bakso", 15000, 2, 30000)
tunai1 = PembayaranTunai("M02", "Rendang", 20000, 1, 20000)
card1 = PembayaranByCard("M03", "Gulai Kikil", 18000, 1, 18000)
tabelHitung = TabelHitungPembayaran("M01", "Bakso", 15000, 2, 30000)
tabelCard = TabelPembayaranByCard("C01", "Debit", "BCA", 50000)
cetak = CetakStruk()
teksStruk = TeksStruk("S001", 30000)
kasir = LoginKasir("admin", "1234")
db = KoneksiDatabase("localhost", "kasirDB", "root", "")


