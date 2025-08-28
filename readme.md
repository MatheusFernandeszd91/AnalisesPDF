A parte do arquivo executável foi feita inteiramente pelo chatgpt, pois era complexo demais. As modificações no código fonte para que as imagen funcionem no arquivo executável também foram feitas por ele. Inicialmente o programa não tinha sido projetado para ser um arquivo executável, então tinha feito ele sozinho mesmo e com as informações dos arquivos aparecendo somente no terminal, mas posteriormente percebi que com um arquivo executável a coisa seria mais prática, então adaptei ele para isso.

Caso o código fonte do arquivo for modificado precisará refazer o arquivo executável, se for preciso use:
pyinstaller --onefile --noconsole --add-data "assets;assets" index.py

o arquivo index.spec e as pastas build e dist também foi criada automaticamente pelo comando para que o arquivo executável funcione. Então quando for mudar o arquivo e quiser o executável novamente apague o arquivo e a pasta que citei e coloque o código pyinstaller --onefile --noconsole --add-data "assets;assets" index.py no terminal para que ele crie novamente, depois é só buscar o arquivo executável na pasta em que ele foi criada e mover para o semanal.

Se você tentar rodar em outro computador provavelmente não conseguirá, pois os diretórios usados para a junção dos arquivos são desse computador específico