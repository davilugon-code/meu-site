from pathlib import Path

caminho_do_arquivo  = Path("cliente_biblioteca.txt")

nome = input("Digite seu nome: ")
telefone = input("Digite seu número de telefone: ")
numero_do_cartao = input("Digite o número do cartão: ")

with caminho_do_arquivo.open(mode='a') as arquivo:
    arquivo.write(f"{nome}, {telefone}, {numero_do_cartao}\n")
print("Cliente cadastrado com sucesso! ")


import datetime

now = datetime.datetime.now()

print("Data e hora atual: ", now)


import random

numero_aleatorio = random.randint(1,100)

print("numero aleatorrio entre 1  e 100: ", numero_aleatorio)