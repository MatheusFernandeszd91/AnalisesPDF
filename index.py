import sys, os
from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton, QLabel, QFileDialog, QCheckBox
from PyQt5.QtGui import QIcon, QPixmap, QFont
from juntarpdfs import soma_pdfs

def resource_path(relative_path):
    """Permite acessar recursos mesmo quando empacotado com PyInstaller"""
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)

class JanelaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Junção de PDF")
        self.setFixedSize(686, 336)

        # Ícone da janela
        self.setWindowIcon(QIcon(resource_path("assets/icons/BPM.ico")))

        # Fundo
        label_imagem_background = QLabel(self)
        pixmap = QPixmap(resource_path("assets/images/BrazilParaibaMine.jpg"))
        pixmap = pixmap.scaled(686, 336)  
        label_imagem_background.setPixmap(pixmap)  
        label_imagem_background.setGeometry(0, 0, 800, 336)  

        # Texto
        label_título = QLabel(
            "Olá, deseja somar seus pdf's? Clique em selecionar\n          e em seguida marque a checkbox!",
            self
        )
        label_título.setFont(QFont("poppins", 10))
        label_título.setGeometry(10, 100, 400, 40)
        label_título.setStyleSheet("color:white")

        # Botão
        button_selecionar = QPushButton("SELECIONAR", self)
        button_selecionar.setGeometry(80, 200, 140, 50)
        button_selecionar.setStyleSheet("""
            QPushButton {
                background-color: #357661;   
                color: white;                
                border-radius: 10px;        
                font-size: 16px;            
                font-weight: bold;           
                padding: 10px;
            }
            QPushButton:hover {
                background-color: #2b6352;   
            }
            QPushButton:pressed {
                background-color: #224c3f;
            }
        """)
        button_selecionar.clicked.connect(self.receber_pdfs)

        # Label de feedback
        self.label_feedback = QLabel("Nenhum PDF recebido ainda", self)
        self.label_feedback.setGeometry(20, 250, 460, 100)
        self.label_feedback.setStyleSheet("color:white; font:poppins")

        self.lista_pdfs = []

    def receber_pdfs(self):
        caminhos, _ = QFileDialog.getOpenFileNames(
            self, "Selecione arquivos PDF", "", "Arquivos PDF (*.pdf)"
        )

        if caminhos:
            self.checkbox_avancar = QCheckBox(self)
            self.checkbox_avancar.hide()

            self.label_feedback.setText(f"{len(caminhos)} PDF(s) selecionado(s), avançar?")

            self.checkbox_avancar.show()
            self.checkbox_avancar.setGeometry(192, 286, 100, 30)
            self.checkbox_avancar.clicked.connect(lambda: self.checkbox_clicada(caminhos))

    def checkbox_clicada(self, caminhos):
        if self.checkbox_avancar.isChecked():
            soma_pdfs(caminhos)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    janela = JanelaPrincipal()
    janela.show()
    sys.exit(app.exec_())