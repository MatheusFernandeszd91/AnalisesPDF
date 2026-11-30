Caso o código fonte do arquivo for modificado precisará refazer o arquivo executável, se for preciso use esse código em um terminal (precisa ter de antemão a biblioteca pyinstaller instalado):

pyinstaller --onefile --noconsole --add-data "assets;assets" --add-data "Tesseract-OCR;Tesseract-OCR" --add-data "poppler-25.12.0;poppler-25.12.0" --hidden-import=pytesseract --hidden-import=PIL --hidden-import=pdf2image index.py

Caso o código fonte do arquivo for modificado precisará refazer o arquivo executável, se for preciso use esse código em um terminal:

pyinstaller --onefile --noconsole --add-data "assets;assets" --add-data "Tesseract-OCR;Tesseract-OCR" --add-data "poppler;poppler" --hidden-import=pytesseract --hidden-import=PIL --hidden-import=pdf2image index.py

o arquivo index.spec e as pastas build e dist foram criadas automaticamente pelo comando que torna o código em arquivo executável. OBS: O arquivo executável fica dentro da pasta "dist"

Como funciona esse aplicativo funciona?

 Você clica no botão "selecionar" e escolhe que pdfs você quer que sejam somados. Após isso ele procura o nome da máquina em cada folha para assim poder ser renomeado e somado com os pdfs semanais da pasta de produção. Se der erro em algum arquivo em que ele não foi reconhecido você muda o nome dele exatamente para o que pdf correspondente que está na pasta produção, após isso você clica novamente em selecionar, seleciona o arquivo que você renomeu e escolhe a opção de juntar de forma simples. Dessa forma invés do código procurar linha por linha o nome da máquina ele irá somente comparar o nome do seu arquivo com o da pasta de produção.

 Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
 .\venv\Scripts\Activate.ps1