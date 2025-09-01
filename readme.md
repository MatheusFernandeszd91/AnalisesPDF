Caso o código fonte do arquivo for modificado precisará refazer o arquivo executável, se for preciso use:
pyinstaller --onefile --noconsole --add-data "assets;assets" index.py

o arquivo index.spec e as pastas build e dist também foi criada automaticamente pelo comando para que o arquivo executável funcione. Então quando for mudar o arquivo e quiser o executável novamente apague o arquivo e a pasta que citei e coloque o código pyinstaller --onefile --noconsole --add-data "assets;assets" index.py no terminal para que ele crie novamente, depois é só buscar o arquivo executável na pasta em que ele foi criada e mover para o semanal.

Se você tentar rodar em outro computador provavelmente não conseguirá, pois os diretórios usados para a junção dos arquivos são desse computador específico