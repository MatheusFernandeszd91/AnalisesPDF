import os
from pdf2image import convert_from_path
from pytesseract import pytesseract

poppler_path = r"C:\poppler-25.07.0\Library\bin" #Precisa para funcionar
diretorio = r"C:\Users\BPM A-0110\OneDrive\Documentos\Junção_Checklists\renomeio_arquivo\pdfs" #Pega os pdfs desse diretório

pdfs = os.listdir(diretorio)

for arquivo in pdfs:
    if arquivo.lower().endswith(".pdf"):  # só processa PDFs
        pdf_path = os.path.join(diretorio, arquivo)
        print(f"Convertendo: {arquivo}")

        image = convert_from_path(pdf_path, poppler_path=poppler_path)
        primeira_pagina = image[0]  # pega apenas a primeira página

        nome_sem_extensao = os.path.splitext(arquivo)[0]
        primeira_pagina.save(os.path.join(diretorio, f"{nome_sem_extensao}-pagina-1.jpg"), "JPEG")

        caminho_teserract = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
        pytesseract.tesseract_cmd = caminho_teserract
        text = pytesseract.image_to_string(os.path.join(diretorio,f"{nome_sem_extensao}-pagina-1.jpg"))
        linhas = text.split("/n")

        for linha in linhas:
            if not linha.isspace() and len(linha)>0:
                print(linha)

            print(os.path.splitext(arquivo)[0])
            
            if os.path.splitext(arquivo)[0] in linha: #Pega o nome do arquivo 
                print("Achei")
            else:
                print("Não achei")