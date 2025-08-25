import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton, QLabel, QFileDialog, QCheckBox
from PyQt5.QtGui import QIcon, QPixmap, QFont
from juntarpdfs import soma_pdfs

class JanelaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Junção de PDF")
        self.setFixedSize(686,336)

        self.setWindowIcon(QIcon("./assets/icons/BPM.ico"))

        label_imagem_background = QLabel(self)
        pixmap = QPixmap("./assets/images/BrazilParaibaMine.jpg") # Carrega a imagem
        pixmap = pixmap.scaled(686, 336) # Ajusta o tamanho largura x altura
        label_imagem_background.setPixmap(pixmap) # Coloca a imagem no label
        label_imagem_background.setGeometry(0,0,800,336) # Define posição do label na janela

        label_título = QLabel("Olá, deseja somar seus pdf's? Clique em selecionar\n          e em seguida marque a checkbox!",self)
        label_título.setFont(QFont("poppins", 10))
        label_título.setGeometry(10,100,400,40)
        label_título.setStyleSheet("color:white")

        button_selecionar = QPushButton("SELECIONAR",self)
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

        # Label só para feedback
        self.label_feedback = QLabel("Nenhum PDF recebido ainda", self)
        self.label_feedback.setGeometry(20, 250, 460, 100)
        self.label_feedback.setStyleSheet("color:white; font:poppins")

        self.lista_pdfs = []

    def receber_pdfs(self):
        caminhos, _ = QFileDialog.getOpenFileNames(self,"Selecione arquivos PDF","","Arquivos PDF (*.pdf)")

        '''
        Explicando: o método getOpenFileNames retorna uma tupla, que é os diretórios dos arquivos pdf e um filtro usado, quando o usuário escolhe os arquivos isso retorna uma lista que vai para o objeto "caminhos", o _ é somente para guardar o filtro usado, e é usado o _ pois é uma convenção meio que dizendo que isso não vai ser útil, se fosse poderia usar algo como filtro_usado, se fôssemos usar ele retornaria a string "Arquivos PDF (*.pdf)"

        a primeira string é definindo o título da janela que abrir quando for escolher algum arquivo, o segundo é uma predefinição do nome que aparece no entry da janela quando vai escolher algum arquivo (tipo um placeholder), o terceiro é outro campo que aparece ao lado do entry, o (*.pdf) vai filtrar somente os arquivos que terminam com .pdf, ou seja, só vai mostrar os arquivos pdf.
        '''

        if caminhos:  # Verifica se o usuário selecionou algo
            self.lista_pdfs = caminhos

            self.checkbox_avancar = QCheckBox(self)
            self.checkbox_avancar.hide() #oculta a checkbox

            self.label_feedback.setText(f"{len(caminhos)} PDF(s) selecionado(s), avançar?")

            if(len(caminhos) >= 10):
                self.checkbox_avancar.show() #mostra a checkbox
                self.checkbox_avancar.setGeometry(225,285,100,30)
                self.checkbox_avancar.clicked.connect( lambda: self.checkbox_clicada(caminhos)) #lambda: é para a função não ser chamada instantaneamente, a checkbox precisa primeiro ser clicada para depois ser chamada a função.
            
            else:
                self.checkbox_avancar.show()
                self.checkbox_avancar.setGeometry(220,285,100,30)
                self.checkbox_avancar.clicked.connect( lambda: self.checkbox_clicada(caminhos)) 

    def checkbox_clicada(self,caminhos):
        if self.checkbox_avancar.isChecked():
            soma_pdfs(caminhos)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    janela = JanelaPrincipal()
    janela.show()
    sys.exit(app.exec_())
