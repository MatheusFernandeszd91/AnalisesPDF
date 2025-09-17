import os
from pdf2image import convert_from_path
from pytesseract import pytesseract

poppler_path = r"C:\poppler-25.07.0\Library\bin" #Precisa para funcionar
diretorio = r"C:\Users\BPM A-0110\OneDrive\Documentos\Junção_Checklists\renomeio_arquivo\pdfs"
caminho_pdfs_usuario = r"C:\Users\BPM A-0110\Downloads\CHECKLIST - MATHEUS\CHECKLISTS - DIGITALIZADOS"

def Renomear_arquivos(pdfs):
    for arquivo in pdfs:
        if arquivo.endswith(".pdf"):  # só processa PDFs
            print(f"Convertendo: {arquivo}")

            image = convert_from_path(arquivo, poppler_path=poppler_path)
            primeira_pagina = image[0]  # pega apenas a primeira página

            nome_sem_extensao = os.path.splitext(arquivo)[0]
            primeira_pagina.save(os.path.join(diretorio, f"{nome_sem_extensao}-pagina-1.jpg"), "JPEG")

            caminho_teserract = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
            pytesseract.tesseract_cmd = caminho_teserract
            text = pytesseract.image_to_string(os.path.join(diretorio,f"{nome_sem_extensao}-pagina-1.jpg"))
            linhas = text.split("\n")

            for linha in linhas:
                if not linha.isspace() and len(linha)>0:
                    print(linha)
                
                if "BOB VOLVO - 02" in linha:
                    print("Achei")
                    antigo = arquivo
                    novo = os.path.join(caminho_pdfs_usuario,"BOB VOLVO - 02.pdf")
                    os.rename(antigo,novo)