import os

PASTA_DOCUMENTOS = "documentos"

if not os.path.exists(PASTA_DOCUMENTOS):
    os.makedirs(PASTA_DOCUMENTOS)


def listar_documentos():
    arquivos = os.listdir(PASTA_DOCUMENTOS)

    if not arquivos:
        print("\nNenhum documento cadastrado.")
        return

    print("\nDOCUMENTOS CADASTRADOS:")
    for arquivo in arquivos:
        nome, extensao = os.path.splitext(arquivo)

        partes = nome.split("_")

        if len(partes) > 1:
            ano = partes[-1]
        else:
            ano = "Não informado"

        print(f"Arquivo: {arquivo}")
        print(f"Tipo: {extensao}")
        print(f"Ano: {ano}")
        print("-" * 30)


def adicionar_documento():
    nome = input("Nome do documento: ")
    ano = input("Ano de publicação: ")
    extensao = input("Extensão (pdf ou epub): ")

    arquivo = f"{nome}_{ano}.{extensao}"

    caminho = os.path.join(PASTA_DOCUMENTOS, arquivo)

    with open(caminho, "w") as f:
        f.write("Documento cadastrado.")

    print("Documento adicionado com sucesso!")


def renomear_documento():
    antigo = input("Nome atual do arquivo: ")
    novo = input("Novo nome do arquivo: ")

    antigo = os.path.join(PASTA_DOCUMENTOS, antigo)
    novo = os.path.join(PASTA_DOCUMENTOS, novo)

    if os.path.exists(antigo):
        os.rename(antigo, novo)
        print("Arquivo renomeado.")
    else:
        print("Arquivo não encontrado.")


def remover_documento():
    arquivo = input("Nome do arquivo para remover: ")

    caminho = os.path.join(PASTA_DOCUMENTOS, arquivo)

    if os.path.exists(caminho):
        os.remove(caminho)
        print("Arquivo removido.")
    else:
        print("Arquivo não encontrado.")


while True:
    print("\n===== BIBLIOTECA DIGITAL =====")
    print("1 - Listar documentos")
    print("2 - Adicionar documento")
    print("3 - Renomear documento")
    print("4 - Remover documento")
    print("5 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        listar_documentos()

    elif opcao == "2":
        adicionar_documento()

    elif opcao == "3":
        renomear_documento()

    elif opcao == "4":
        remover_documento()

    elif opcao == "5":
        print("Encerrando sistema...")
        break

    else:
        print("Opção inválida.")
