import os
from renomeio_arquivo.renomeio_arquivos_usuarios import Renomear_arquivos
from datetime import datetime
from pypdf import PdfWriter
from pathlib import Path

ano_atual = datetime.now().strftime("%Y")

pdfs_nao_encontrados = []

PDFS_SEMANAIS = os.path.join(
    r"\\10.0.0.194\op04.4-ast_produção\1. APRENDIZ - PRODUÇÃO",
    f"7. CHECKLIST {ano_atual}",
    "CHECKLIST - PDF"
)

PASTA_SAIDA = os.path.expanduser(
    r"~\Downloads\CHECKLIST'S ATUALIZADOS"
)

def soma_pdfs(num_pdfs_totais,lista_pdfs_usuario=None):
    contador_pdfs_comentario = 0
    """
    Gera resultados à medida que processa cada arquivo.
    Retorna tupla (estado: bool, nome_arquivo: str, mensagem: str) a cada yield.
    """
    for pdf_usuario in lista_pdfs_usuario:
        novo_nome = Renomear_arquivos(pdf_usuario)

        encontrado = False
        for pdf_semanal in os.listdir(PDFS_SEMANAIS):
            if novo_nome == pdf_semanal:
                encontrado = True
                contador_pdfs_comentario += 1
                merger = PdfWriter()
                caminho_pdf_semanal = os.path.join(PDFS_SEMANAIS, pdf_semanal)
                merger.append(caminho_pdf_semanal)
                merger.append(pdf_usuario)
                nome_final = os.path.basename(pdf_semanal)

                os.makedirs(PASTA_SAIDA, exist_ok=True)

                caminho_saida = os.path.join(PASTA_SAIDA, nome_final)

                caminho_saida = os.path.join(PASTA_SAIDA, nome_final)

                with open(caminho_saida, "wb") as arquivo_saida:
                    merger.write(arquivo_saida)
                merger.close()

                mensagem = f"✅ PDFs combinados e salvos como '{nome_final}'!"
                mensagem_contador_pdfs = f"Foram analisados {contador_pdfs_comentario}/{num_pdfs_totais} arquivos."
                yield (mensagem,mensagem_contador_pdfs)
                os.remove(pdf_usuario) # esse yield retorna o valor booleano true quando ele de fato é encontrado e renomeado, junto da mensagem.

                break

        if not encontrado:
            contador_pdfs_comentario += 1
            mensagem = f"❌'{novo_nome}' não condiz com nenhum dos PDFs semanais!"
            mensagem_contador_pdfs = f"Foram analisados {contador_pdfs_comentario}/{num_pdfs_totais} arquivos."
            yield (mensagem,mensagem_contador_pdfs)
            pdfs_nao_encontrados.append(pdf_usuario)

    pasta_usuario = Path(pdf_usuario).parent

    for arquivo in os.listdir(pasta_usuario):
        if arquivo.endswith(".jpg" or ".pdf"):
            caminho_arquivo = os.path.join(pasta_usuario, arquivo)
            os.remove(caminho_arquivo)
                
    mensagem = "✅ Todos os seus arquivos foram analisados."
    mensagem_contador_pdfs = f"Foram analisados {contador_pdfs_comentario}/{num_pdfs_totais} arquivos."
    yield (mensagem,mensagem_contador_pdfs)

    pasta_usuario = os.path.dirname(pdf_usuario)
    print(pasta_usuario)
    
    for foto in os.listdir(pasta_usuario):
        if foto.endswith(".jpg"):
            caminho_foto = os.path.join(pasta_usuario, foto)
            os.remove(caminho_foto)

    mensagem = "✅ Todos os seus arquivos foram analisados."
    mensagem_contador_pdfs = f"Foram analisados {contador_pdfs_comentario}/{num_pdfs_totais} arquivos."
    yield (mensagem,mensagem_contador_pdfs)
    
    print(mensagem)

    if pdfs_nao_encontrados:
        print("\nNão foram encontrados os seguintes pdfs:")
        for pdf in pdfs_nao_encontrados:
            print("\n",pdf)

def soma_pdfs_simples(num_pdfs_totais,lista_pdfs_usuario=None):
    contador_pdfs_comentario = 0
    for pdf_usuario in lista_pdfs_usuario:
        encontrado_simples = False
        nome_arquivo_usuario_simples = os.path.basename(pdf_usuario)

        for pdf_semanal in os.listdir(PDFS_SEMANAIS):
            if nome_arquivo_usuario_simples == pdf_semanal:
                contador_pdfs_comentario += 1
                encontrado_simples = True

                merger = PdfWriter()
                os.makedirs(PASTA_SAIDA, exist_ok=True)

                merger = PdfWriter()

                caminho_pdf_semanal = os.path.join(PDFS_SEMANAIS, pdf_semanal)
                merger.append(caminho_pdf_semanal)
                merger.append(pdf_usuario)
                nome_final = os.path.basename(pdf_semanal)
                caminho_saida = os.path.join(PASTA_SAIDA, nome_final)
                with open(caminho_saida, "wb") as arquivo_saida:
                    merger.write(arquivo_saida)
                merger.close()

                mensagem = f"✅ PDFs combinados e salvos como '{nome_final}'!"
                mensagem_contador_pdfs = f"Foram analisados {contador_pdfs_comentario}/{num_pdfs_totais} arquivos."

                merger.write(nome_final)
                merger.close()

                    
                break

        if not encontrado_simples:
            contador_pdfs_comentario += 1

            mensagem = f"❌'{pdf_usuario}' não condiz com nenhum dos PDFs semanais!"
            mensagem_contador_pdfs = f"Foram analisados {contador_pdfs_comentario}/{num_pdfs_totais} arquivos."
            yield (mensagem,mensagem_contador_pdfs)
            pdfs_nao_encontrados.append(nome_arquivo_usuario_simples)

    pasta_usuario = Path(pdf_usuario).parent
    
    for arquivo in os.listdir(pasta_usuario):
        if arquivo.endswith(".jpg" or ".pdf"):
            caminho_arquivo = os.path.join(pasta_usuario, arquivo)
            os.remove(caminho_arquivo)

    mensagem = "✅ Todos os seus arquivos foram analisados."
    mensagem_contador_pdfs = f"Foram analisados {contador_pdfs_comentario}/{num_pdfs_totais} arquivos."
    yield (mensagem,mensagem_contador_pdfs)
