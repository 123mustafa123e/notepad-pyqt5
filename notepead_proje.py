from PyQt5.QtWidgets import *
import sys
import os


class Noteped(QWidget):
    def __init__(self):
        super().__init__()
        
        self.init_ui()
        
    def init_ui(self):
        
        # yazı alanı oluşturmak için QTextEdit kullanılıyor
        self.yazi_alani = QTextEdit()
        #bu butonları oluşturmak için QPushButton kullanılıyot
        self.ac = QPushButton("aç")
        self.temizle = QPushButton("temizle")
        self.kaydet = QPushButton("kaydet")
        
        # burada hbox oluşturarak o kutulara temizle kaydet ve aç özelliklerini atadık 
        h_box = QHBoxLayout()
        h_box.addWidget(self.ac)
        h_box.addWidget(self.temizle)
        h_box.addWidget(self.kaydet)
        
        v_box = QVBoxLayout()
        v_box.addWidget(self.yazi_alani)
        v_box.addLayout(h_box)
        
        self.setLayout(v_box)
        self.setWindowTitle("notepead")
        
        self.ac.clicked.connect(self.dosya_ac)
        self.temizle.clicked.connect(self.yaziyi_temizle)
        self.kaydet.clicked.connect(self.dosya_kaydet)
        
        
        
    def dosya_ac(self):                                          # burada os modülüyle kullandığım parametre verdiğimiz değere göre bilgisayarımızın yolunu buluyor
        dosya_ismi = QFileDialog.getOpenFileName(self,"Dosya aç",os.getenv("HOME"))
        with open(dosya_ismi[0],"r") as file:
            self.yazi_alani.setText(file.read())
    
    def yaziyi_temizle(self):
        self.yazi_alani.clear()
    
    def dosya_kaydet(self):
        dosya_ismi = QFileDialog.getSaveFileName(self,"Dosya kaydet",os.getenv("HOME"))
        with open(dosya_ismi[0],"w") as file:
            file.write(self.yazi_alani.toPlainText())
            
class Menu(QMainWindow):
    def __init__(self):
        super().__init__()
        
        #menu kısmına noteped kısmını ekledik
        self.pencere = Noteped()
        #bu komut ile pencerenin içine atadık
        self.setCentralWidget(self.pencere)
        
        self.menuleri_olustur()
    
    def menuleri_olustur(self):
        
        menubar = self.menuBar()
        
        dosya = menubar.addMenu("dosya")
        
        dosya_ac = QAction("Dosya Aç",self)
        dosya_ac.setShortcut("Ctrl+O")
        
        dosya_kaydet = QAction("Dosya Kaydet",self)
        dosya_kaydet.setShortcut("Ctrl+S")
        
        temizle = QAction("Dosya Temizle",self)
        temizle.setShortcut("Ctrl+X")
        
        cikiş = QAction("Çıkış",self)
        cikiş.setShortcut("Ctrl+Q")
        
        dosya.addAction(dosya_ac)
        dosya.addAction(dosya_kaydet)
        dosya.addAction(temizle)
        dosya.addAction(cikiş)
        
        self.setWindowTitle("Menü İşlemleri")
        self.show()
        
        #bu triggered ile hangi komutum çalıştığını anlamamızı sağlıyor
        dosya.triggered.connect(self.response) 
           
    def response(self,action):
        # yukarıda yazdığımız komutların aynılarını yazmamak için pencerenin içinde kullandığımız noteped özelliklerini kullanıyoruz
        #buda bize nesneye dayalı programlamanın güzelliğini gösteriyor
            if action.text() ==  "Dosya Aç":
                self.pencere.dosya_ac()
                
            elif action.text() == "Dosya Kaydet":
                self.pencere.dosya_kaydet()
                
            elif action.text() == "Dosya Temizle":
                self.pencere.yaziyi_temizle()
                
            elif action.text() == "Çıkış":
                qApp.quit() #bu komut ile çıkış yapa biliyoruz ama QApp komutunu import etmeti unutmayalım 
        
       
    
app = QApplication(sys.argv)
window = Menu()
sys.exit(app.exec_())



