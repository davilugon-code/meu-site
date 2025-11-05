# Projeto Lojinha
def cadastros_clientes(nome, email, telefone):
    with open("clientes.txt", "a") as arquivo:
        arquivo.write(f"{nome}, {email}, {telefone}\n")

def lista_clientes():
    try:
        with open("clientes.txt", "r") as arquivo:
            clientes = arquivo.readlines()
            if not cliente: 
                print("Nenhum cliente cadastrado. ")
            else:
                print("Lista de clientes cadastrados: ")
                for cliente in clientes:
                    nome, email, telefone = cliente.strip().split(",")
                    print(f"Nome: {nome}, E-mail: {email}, Telefone: {telefone}")
    except FlieNotFoundError:
        print("Nenhum cliente cadastrado. ")

# Manipulação de arquivos
def salvar_em_arquivos(dados, nome_arquivo):
    with open(nome_arquivo, "w") as arquivo:
        for dado in dados:
            arquivo.write(f"{dado}\n")


def ler_arquivo(nome_arquivo):
    try:
        with open(nome_arquivo, "r") as arquivo:
            return arquivo.readlines()
    except FileNotFoundError:
        return[]
    
# TEstar as funções criadas
cadastros_clientes("João", "joao@email.com", "123456789")
cadastros_clientes("Maria", "maria@email.com", "987654321")
listar_clientes()