from pylovepdf.ilovepdf import ILovePdf
import os
from renomeio_arquivo.renomeio_arquivos_usuarios import Renomear_arquivos
from datetime import datetime
ano_atual = datetime.now().strftime("%Y")

pdfs_nao_encontrados = []

PUBLIC_KEY = "project_public_e95c56074b3098c8d73df5d96c815669_PwZWH39ba970b51131ae53000eaa82c6c4959"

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
    ilovepdf = ILovePdf(PUBLIC_KEY, verify_ssl=True)

    for pdf_usuario in lista_pdfs_usuario:
        novo_nome = Renomear_arquivos(pdf_usuario)

        encontrado = False
        for pdf_semanal in os.listdir(PDFS_SEMANAIS):
            if novo_nome == pdf_semanal:
                encontrado = True
                contador_pdfs_comentario += 1
                task = ilovepdf.new_task("merge")

                caminho_pdf_semanal = os.path.join(PDFS_SEMANAIS, pdf_semanal)
                task.add_file(caminho_pdf_semanal)
                task.add_file(pdf_usuario)

                os.makedirs(PASTA_SAIDA, exist_ok=True)
                task.set_output_folder(PASTA_SAIDA)

                task.execute()
                task.download()
                task.delete_current_task()

                nome_final = os.path.basename(pdf_semanal)

                # renomeia o PDF baixado
                for nome in os.listdir(PASTA_SAIDA):
                    if nome.startswith("merge") and nome.endswith(".pdf"):
                        arquivo_baixado = os.path.join(PASTA_SAIDA, nome)
                        novo_caminho = os.path.join(PASTA_SAIDA, nome_final)
                        os.rename(arquivo_baixado, novo_caminho)

                        mensagem = f"✅ PDFs combinados e salvos como '{nome_final}'!"
                        mensagem_contador_pdfs = f"Foram analisados {contador_pdfs_comentario}/{num_pdfs_totais} arquivos."
                        yield (mensagem,mensagem_contador_pdfs)
                        os.remove(pdf_usuario)

                        # esse yield retorna o valor booleano true quando ele de fato é encontrado e renomeado, junto da mensagem.

                        break

                    elif (nome in os.listdir(PASTA_SAIDA)):
                        arquivo_baixado = os.path.join(PASTA_SAIDA, nome)

                        nome_base, extensao = os.path.splitext(nome_final)
                        novo_nome = f"{nome_base} (1){extensao}"

                        novo_caminho = os.path.join(PASTA_SAIDA, novo_nome)
                        os.rename(arquivo_baixado, novo_caminho)

                        mensagem = f"✅ PDFs combinados e salvos como '{nome_final}'!"
                        mensagem_contador_pdfs = f"Foram analisados {contador_pdfs_comentario}/{num_pdfs_totais} arquivos."
                        yield (mensagem,mensagem_contador_pdfs)
                        os.remove(pdf_usuario)

                        break

                break  # achou o PDF, não precisa continuar procurando

        if not encontrado:
            contador_pdfs_comentario += 1
            mensagem = f"❌'{novo_nome}' não condiz com nenhum dos PDFs semanais!"
            mensagem_contador_pdfs = f"Foram analisados {contador_pdfs_comentario}/{num_pdfs_totais} arquivos."
            yield (mensagem,mensagem_contador_pdfs)
            pdfs_nao_encontrados.append(pdf_usuario)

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
    ilovepdf = ILovePdf(PUBLIC_KEY, verify_ssl=True)
    for pdf_usuario in lista_pdfs_usuario:
        encontrado_simples = False
        nome_arquivo_usuario_simples = os.path.basename(pdf_usuario)
        for pdf_semanal in os.listdir(PDFS_SEMANAIS):
            if nome_arquivo_usuario_simples == pdf_semanal:
                contador_pdfs_comentario += 1
                encontrado_simples = True
                task = ilovepdf.new_task("merge")

                caminho_pdf_semanal = os.path.join(PDFS_SEMANAIS, pdf_semanal)
                task.add_file(caminho_pdf_semanal)
                task.add_file(pdf_usuario)

                os.makedirs(PASTA_SAIDA, exist_ok=True)
                task.set_output_folder(PASTA_SAIDA)

                task.execute()
                task.download()
                task.delete_current_task()

                nome_final = os.path.basename(nome_arquivo_usuario_simples)

                for nome in os.listdir(PASTA_SAIDA):
                    if nome.startswith("merge") and nome.endswith(".pdf"):
                        arquivo_baixado = os.path.join(PASTA_SAIDA, nome)
                        novo_caminho = os.path.join(PASTA_SAIDA, nome_final)
                        os.rename(arquivo_baixado, novo_caminho)

                        mensagem = f"✅ PDFs combinados e salvos como '{nome_final}'!"
                        mensagem_contador_pdfs = f"Foram analisados {contador_pdfs_comentario}/{num_pdfs_totais} arquivos"
                        yield (mensagem,mensagem_contador_pdfs)
                        os.remove(pdf_usuario)

                        # esse yield retorna o valor booleano true quando ele de fato é encontrado e renomeado, junto da mensagem.

                        break
                    
                    elif (nome in os.listdir(PASTA_SAIDA)):
                        arquivo_baixado = os.path.join(PASTA_SAIDA, nome)

                        nome_base, extensao = os.path.splitext(nome_final)
                        novo_nome = f"{nome_base} (1){extensao}"

                        novo_caminho = os.path.join(PASTA_SAIDA, novo_nome)
                        os.rename(arquivo_baixado, novo_caminho)

                        mensagem = f"✅ PDFs combinados e salvos como '{nome_final}'!"
                        mensagem_contador_pdfs = f"Foram analisados {contador_pdfs_comentario}/{num_pdfs_totais} arquivos."
                        yield (mensagem,mensagem_contador_pdfs)
                        os.remove(pdf_usuario)

                        break
                    
                break  # achou o PDF, não precisa continuar procurando

        if not encontrado_simples:
            mensagem = f"❌'{pdf_usuario}' não condiz com nenhum dos PDFs semanais!"
            mensagem_contador_pdfs = f"Foram analisados {contador_pdfs_comentario}/{num_pdfs_totais} arquivos."
            yield (mensagem,mensagem_contador_pdfs)
            pdfs_nao_encontrados.append(nome_arquivo_usuario_simples)

    mensagem = "✅ Todos os seus arquivos foram analisados."
    mensagem_contador_pdfs = f"Foram analisados {contador_pdfs_comentario}/{num_pdfs_totais} arquivos."
    yield (mensagem,mensagem_contador_pdfs)
