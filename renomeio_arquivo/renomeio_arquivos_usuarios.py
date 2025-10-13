import os
from pdf2image import convert_from_path
from pytesseract import pytesseract

poppler_path = r"C:\poppler-25.07.0\Library\bin" #Precisa para funcionar
diretorio = r"C:\Users\BPM A-0110\Downloads\CHECKLIST - MATHEUS\CHECKLISTS - DIGITALIZADOS"
caminho_teserract = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
pytesseract.tesseract_cmd = caminho_teserract

def Renomear_arquivos(pdf):

    if pdf.endswith(".pdf"):  # só processa PDFs
        print(f"Convertendo: {pdf}")

        image = convert_from_path(pdf, poppler_path=poppler_path)
        primeira_pagina = image[0]  # pega apenas a primeira página

        nome_sem_extensao = os.path.splitext(pdf)[0]
        primeira_pagina.save(os.path.join(diretorio, f"{nome_sem_extensao}-pagina-1.jpg"), "JPEG")

        
        text = pytesseract.image_to_string(os.path.join(diretorio,f"{nome_sem_extensao}-pagina-1.jpg"))
        linhas = text.split("\n")

        for linha in linhas:

            if "BOB VOLVO - 02" in linha:
                print("Achei")
                return "BOB VOLVO - 02.pdf"
            
            elif "BOBCAT 226 2013 - 03" in linha:
                print("Achei")
                return "BOBCAT 226 2013 - 03.pdf"
            
            elif "BOBCAT 226 2015 - 04" in linha:
                print("Achei")
                return "BOBCAT 226 2015 - 04.pdf"
            
            elif "BOBCAT 226 2015 - 05" in linha:
                print("Achei")
                return "BOBCAT 226 2015 - 05.pdf"

            elif "BOBCAT 242 - 01" in linha:
                print("Achei")
                return "BOBCAT 242 - 01.pdf"
            
            elif "1113" in linha:
                print("Achei")
                return "CAÇAMBA 1113.pdf"
            
            elif "2324" in linha:
                print("Achei")
                return "CAÇAMBA 2324.pdf"
            
            elif "FORD" in linha:
                print("Achei")
                return "CAÇAMBA FORD.pdf"
            
            elif "CAÇAMBINHA AZUL" in linha:
                print("Achei")
                return "CAÇAMBINHA AZUL.pdf"
            
            elif "CAÇAMBINHA VERMELHA" in linha:
                print("Achei")
                return "CAÇAMBINHA VERMELHA.pdf"

            elif "CARRO STRADA" in linha:
                print("Achei")
                return "CARRO STRADA.pdf"
            
            elif "ELEVADOR BANQUETA 1" in linha:
                print("Achei")
                return "ELEVADOR BANQUETA 1.pdf"
            
            elif "ELEVADOR BANQUETA ESTRADA" in linha:
                print("Achei")
                return "ELEVADOR BANQUETA ESTRADA.pdf"
            
            elif "GA - 55" in linha:
                print("Achei")
                return "GA - 55.pdf"
            
            elif "GA - 90" in linha:
                print("Achei")
                return "GA - 90.pdf"
            
            elif "GA - 160" in linha:
                print("Achei")
                return "GA - 160.pdf"
            
            elif "GUINHO BANQUETA 3" in linha:
                print("Achei")
                return "GUINCHO BANQUETA 3.pdf"
            
            elif "KSS" in linha:
                print("Achei")
                return "MÁQUINA CLASSIFICADORA - KSS.pdf"
            
            elif "CARREGADEIRA 924H" in linha:
                print("Achei")
                return "PÁ CARREGADEIRA.pdf"
            
            elif "PENEIRA GRANDE" in linha:
                print("Achei")
                return "PENEIRA GRANDE.pdf"
            
        else:
            print("Não foi encontrado nenhum arquivo.")