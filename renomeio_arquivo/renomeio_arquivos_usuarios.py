import os
from pdf2image import convert_from_path
from pytesseract import pytesseract

poppler_path = os.path.join(os.getcwd(), "poppler-25.12.0", "Library", "bin")
diretorio = r"C:\Users\BPM A-0110\Documents\CHECKLIST\CHECKLISTS - DIGITALIZADOS"
caminho_tesseract = os.path.join("Tesseract-OCR", "tesseract.exe")
pytesseract.tesseract_cmd = caminho_tesseract

MAPA_PDFS = {
    "BOB VOLVO - 02": "BOB VOLVO - 02.pdf",
    "BOBCAT 226 2013 - 03": "BOBCAT 226 2013 - 03.pdf",
    "BOBCAT 226 2015 - 04": "BOBCAT 226 2015 - 04.pdf",
    "BOBCAT 226 2015 - 05": "BOBCAT 226 2015 - 05.pdf",
    "BOBCAT 242 - 01": "BOBCAT 242 - 01.pdf",
    "1113": "CAÇAMBA 1113.pdf",
    "2324": "CAÇAMBA 2324.pdf",
    "FORD": "CAÇAMBA FORD.pdf",
    "AZUL": "CAÇAMBINHA AZUL.pdf",
    "VERMELHA": "CAÇAMBINHA VERMELHA.pdf",
    "CARRO STRADA": "CARRO STRADA.pdf",
    "ELEVADOR BANQUETA 1": "ELEVADOR BANQUETA 1.pdf",
    "ELEVADOR BANQUETA ESTRADA": "ELEVADOR BANQUETA ESTRADA.pdf",
    "GA - 55": "GA - 55.pdf",
    "GA - 90": "GA - 90.pdf",
    "GA - 160": "GA - 160.pdf",
    "GUINHO BANQUETA 3": "GUINCHO BANQUETA 3.pdf",
    "KSS": "MÁQUINA CLASSIFICADORA - KSS.pdf",
    "CARREGADEIRA 924H": "PÁ CARREGADEIRA 924H.pdf",
    "K922": "PÁ CARREGADEIRA KRAFT.PDF",
    "PENEIRA G": "PENEIRA GRANDE.pdf"
}

def Renomear_arquivos(pdf):

    if pdf.endswith(".pdf"):  # só processa PDFs
        print(f"Convertendo: {pdf}")

        image = convert_from_path(pdf, poppler_path=poppler_path)
        primeira_pagina = image[0]  # pega apenas a primeira página

        nome_sem_extensao = os.path.splitext(pdf)[0]
        primeira_pagina.save(os.path.join(diretorio, f"{nome_sem_extensao}-pagina-1.jpg"), "JPEG")

        text = pytesseract.image_to_string(os.path.join(diretorio,f"{nome_sem_extensao}-pagina-1.jpg"))

        texto = text.upper()

        for palavra_chave, nome_pdf in MAPA_PDFS.items():
            if palavra_chave in texto:
                print("ARQUIVO ENCONTRADO")
                return nome_pdf

        linhas = text.split("\n")

        texto = text.upper()

        if "BOB VOLVO - 02" in texto:
            print("ARQUIVO ENCONTRADO")
            return "BOB VOLVO - 02.pdf"
        
        elif "BOBCAT 226 2013 - 03" in texto:
            print("ARQUIVO ENCONTRADO")
            return "BOBCAT 226 2013 - 03.pdf"
        
        elif "BOBCAT 226 2015 - 04" in texto:
            print("ARQUIVO ENCONTRADO")
            return "BOBCAT 226 2015 - 04.pdf"
        
        elif "BOBCAT 226 2015 - 05" in texto:
            print("ARQUIVO ENCONTRADO")
            return "BOBCAT 226 2015 - 05.pdf"

        elif "BOBCAT 242 - 01" in texto:
            print("ARQUIVO ENCONTRADO")
            return "BOBCAT 242 - 01.pdf"
        
        elif "1113" in texto:
            print("ARQUIVO ENCONTRADO")
            return "CAÇAMBA 1113.pdf"
        
        elif "2324" in texto:
            print("ARQUIVO ENCONTRADO")
            return "CAÇAMBA 2324.pdf"
        
        elif "FORD" in texto:
            print("ARQUIVO ENCONTRADO")
            return "CAÇAMBA FORD.pdf"
        
        elif "AZUL" in texto:
            print("ARQUIVO ENCONTRADO")
            return "CAÇAMBINHA AZUL.pdf"
        
        elif "VERMELHA" in texto:
            print("ARQUIVO ENCONTRADO")
            return "CAÇAMBINHA VERMELHA.pdf"

        elif "CARRO STRADA" in texto:
            print("ARQUIVO ENCONTRADO")
            return "CARRO STRADA.pdf"
        
        elif "ELEVADOR BANQUETA 1" in texto:
            print("ARQUIVO ENCONTRADO")
            return "ELEVADOR BANQUETA 1.pdf"
        
        elif "ELEVADOR BANQUETA ESTRADA" in texto:
            print("ARQUIVO ENCONTRADO")
            return "ELEVADOR BANQUETA ESTRADA.pdf"
        
        elif "GA - 55" in texto:
            print("ARQUIVO ENCONTRADO")
            return "GA - 55.pdf"
        
        elif "GA - 90" in texto:
            print("ARQUIVO ENCONTRADO")
            return "GA - 90.pdf"
        
        elif "GA - 160" in texto:
            print("ARQUIVO ENCONTRADO")
            return "GA - 160.pdf"
        
        elif "GUINHO BANQUETA 3" in texto:
            print("ARQUIVO ENCONTRADO")
            return "GUINCHO BANQUETA 3.pdf"
        
        elif "KSS" in texto:
            print("ARQUIVO ENCONTRADO")
            return "MÁQUINA CLASSIFICADORA - KSS.pdf"
        
        elif "CARREGADEIRA 924H" in texto:
            print("ARQUIVO ENCONTRADO")
            return "PÁ CARREGADEIRA.pdf"
        
        elif "PENEIRA G" in texto:
            print("ARQUIVO ENCONTRADO")
            return "PENEIRA GRANDE.pdf"
    else:
        print("Não foi encontrado nenhum arquivo.")