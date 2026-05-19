import sys, os
from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton, QLabel, QFileDialog, QCheckBox
from PyQt5.QtGui import QIcon, QPixmap, QFont
from juntar_pdfs_biblio import soma_pdfs, soma_pdfs_simples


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

        self.setWindowIcon(QIcon(resource_path("assets/icons/BPM.ico")))

        label_imagem_background = QLabel(self)
        pixmap = QPixmap(resource_path("assets/images/BrazilParaibaMine.jpg"))
        #Esse resource_path é para que seja possível o executável identificar as imagens
        pixmap = pixmap.scaled(686, 336)
        label_imagem_background.setPixmap(pixmap)  
        label_imagem_background.setGeometry(0, 0, 800, 336)  

        label_título = QLabel(
            "Olá, deseja somar seus pdf's? Clique em selecionar\n"
            "          e em seguida marque a checkbox!", self
        )
        label_título.setFont(QFont("poppins", 10))
        label_título.setGeometry(10, 100, 400, 40)
        label_título.setStyleSheet("color:white")

        button_selecionar = QPushButton("SELECIONAR", self)
        button_selecionar.setGeometry(80, 180, 140, 50)
        #setStyleSheet modifica de acordo com CSS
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

        #Label que mostra ao usuário quantos arquivos pdf foram salvos
        self.label_feedback_selecao = QLabel("Nenhum PDF recebido ainda", self)
        self.label_feedback_selecao.setGeometry(20, 250, 640, 60)
        self.label_feedback_selecao.setStyleSheet("color:white; font:poppins")

        # Label que mostra em tempo real que arquivo foi salvo ou não encontrado
        self.label_feedback_processamento = QLabel("", self)
        self.label_feedback_processamento.setGeometry(15, 305, 640, 30)
        self.label_feedback_processamento.setStyleSheet("color:yellow; font:poppins")

    def receber_pdfs(self):
        caminhos, _ = QFileDialog.getOpenFileNames(
            self, "Selecione arquivos PDF", "", "Arquivos PDF (*.pdf)"
        )

        if caminhos:
            self.checkbox_avancar = QCheckBox("Avançar", self)
            self.checkbox_avancar.setGeometry(193, 254, 100, 30)
            self.checkbox_avancar.show()

            # Atualiza apenas o label de seleção
            num_pfds_totais = len(caminhos)
            self.label_feedback_selecao.setText(f"{num_pfds_totais} PDF(s) selecionado(s), avançar?\n\nCaso queira juntar no método simples marque essa checkbox!")
            self.checkbox_avancar_simples = QCheckBox("Avançar no simples", self)
            self.checkbox_avancar_simples.setGeometry(319, 279, 100, 30)
            self.checkbox_avancar_simples.show()
            self.checkbox_avancar_simples.clicked.connect(lambda: self.checkbox_clicada_simples(num_pfds_totais, caminhos))
            self.checkbox_avancar.clicked.connect(lambda: self.checkbox_clicada(num_pfds_totais, caminhos))

    def checkbox_clicada(self,num_pdfs_totais, caminhos):
        if self.checkbox_avancar.isChecked():
            self.checkbox_avancar.hide()
            self.checkbox_avancar_simples.hide()
            # soma_pdfs agora é um gerador, processa e atualiza a interface em tempo real
            for mensagem,mensagem_contador_pdfs in soma_pdfs(num_pdfs_totais,caminhos):
                self.label_feedback_processamento.setText(mensagem)  # <-- usa o label de processamento
                self.label_feedback_selecao.setText(mensagem_contador_pdfs)
                QApplication.processEvents()  # força refresh da interface
                
    def checkbox_clicada_simples(self,num_pdfs_totais, caminhos):
        if self.checkbox_avancar_simples.isChecked():
            self.checkbox_avancar.hide()
            self.checkbox_avancar_simples.hide()
            for mensagem,mensagem_contador_pdfs in soma_pdfs_simples(num_pdfs_totais,caminhos):
                self.label_feedback_processamento.setText(mensagem)
                self.label_feedback_selecao.setText(mensagem_contador_pdfs)
                QApplication.processEvents()
                
if __name__ == "__main__":
    app = QApplication(sys.argv)
    janela = JanelaPrincipal()
    janela.show()
    sys.exit(app.exec_())
