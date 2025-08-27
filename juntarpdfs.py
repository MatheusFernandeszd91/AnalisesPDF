from pylovepdf.ilovepdf import ILovePdf
import os

# === CONFIGURAÇÃO ===
PUBLIC_KEY = "project_public_e95c56074b3098c8d73df5d96c815669_PwZWH39ba970b51131ae53000eaa82c6c4959"
PDFS_SEMANAIS = os.path.expanduser(r"\\10.0.0.194\op04.4-ast_produção\1. APRENDIZ - PRODUÇÃO\6. CHECKLIST 2025\CHECKLIST - PDF")
PASTA_SAIDA = os.path.expanduser("~\Downloads\CHECKLIST - MATHEUS\CHECKLISTS - SOMADOS")

def soma_pdfs(lista_pdfs_usuario=None):
    ilovepdf = ILovePdf(PUBLIC_KEY, verify_ssl=True)
    lista_pdfs_usuario_errados = []
    for pdf_usuario in lista_pdfs_usuario:
        nome_arquivo_usuario = os.path.basename(pdf_usuario)

        for pdf_semanal in os.listdir(PDFS_SEMANAIS):
            if nome_arquivo_usuario == pdf_semanal:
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

                for nome in os.listdir(PASTA_SAIDA):
                    if nome.startswith("merge") and nome.endswith(".pdf"):
                        arquivo_baixado = os.path.join(PASTA_SAIDA, nome)
                        novo_caminho = os.path.join(PASTA_SAIDA, nome_final)
                        os.rename(arquivo_baixado, novo_caminho)
                        print(f"✅ PDFs combinados com sucesso e salvos como '{nome_final}'!\n\n")
                        break
                break  # já achou, não precisa procurar mais nos semanais. Caso ele não encontre esse break ele vai para o else.

        else:
            # Só cai aqui se NÃO deu break no for → ou seja, não encontrou. Então o else não precisa necessariamente de um if para funcionar.
            print(f"❌ Seu arquivo '{nome_arquivo_usuario}' não condiz com nenhum dos PDFs semanais, por favor, renomeie-o!\n")
            lista_pdfs_usuario_errados.append(nome_arquivo_usuario)
            

    print("\n✅ Todos os arquivos foram processados.\n")

    if len(lista_pdfs_usuario_errados) > 0 :
        print("Aqui está a lista de pdfs errados: ❌\n")
        for pdf in lista_pdfs_usuario_errados:
            print("❌",pdf,"\n")
        print(f"Ao todo teve: {len(lista_pdfs_usuario_errados)} arquivo(s) errado(s).")

if __name__ == "__main__":
    soma_pdfs()
