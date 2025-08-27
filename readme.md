A parte do arquivo executável foi feita inteiramente pelo chatgpt, pois era complexo demais.

Caso o código fonte do arquivo for modificado precisará refazer o arquivo executável, se for preciso use:
pyinstaller --onefile --noconsole --add-data "assets;assets" index.py

o arquivo index.spec e a pasta build também foi criada automaticamente pelo comando para que o arquivo executável funcione.