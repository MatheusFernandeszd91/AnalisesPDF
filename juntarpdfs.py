from pylovepdf.ilovepdf import ILovePdf
import os

PUBLIC_KEY = "project_public_e95c56074b3098c8d73df5d96c815669_PwZWH39ba970b51131ae53000eaa82c6c4959"

PDFS_SEMANAIS = os.path.expanduser(
    r"\\10.0.0.194\op04.4-ast_produção\1. APRENDIZ - PRODUÇÃO\6. CHECKLIST 2025\CHECKLIST - PDF"
)

PASTA_SAIDA = os.path.expanduser(
    r"~\Downloads\CHECKLIST - MATHEUS\CHECKLISTS - SOMADOS"
)

def soma_pdfs(lista_pdfs_usuario=None):
    """
    Gera resultados à medida que processa cada arquivo.
    Retorna tupla (estado: bool, nome_arquivo: str, mensagem: str) a cada yield.
    """
    ilovepdf = ILovePdf(PUBLIC_KEY, verify_ssl=True)

    for pdf_usuario in lista_pdfs_usuario:
        nome_arquivo_usuario = os.path.basename(pdf_usuario)

        encontrado = False
        for pdf_semanal in os.listdir(PDFS_SEMANAIS):
            if nome_arquivo_usuario == pdf_semanal:
                encontrado = True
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
                        yield (True, nome_final, mensagem)

                        # esse yield retorna o valor booleano true quando ele de fato é encontrado e renomeado, junto da mensagem.

                        break

                break  # achou o PDF, não precisa continuar procurando

        if not encontrado:
            mensagem = f"❌'{nome_arquivo_usuario}' não condiz com nenhum dos PDFs semanais!"
            yield (False, nome_arquivo_usuario, mensagem)
    
    mensagem = "✅ Todos os seus arquivos foram analisados."
    yield (True, nome_arquivo_usuario, mensagem)