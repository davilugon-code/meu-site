senha_correta = 'python'
tentativa = input(str("Bem vindo! Digite a senha: "))

# While utiliza o "enquanto for verdadeiro"
while tentativa != senha_correta:
    tentativa = input("")
    if tentativa != senha_correta:
        print("Senha incorreta, Tente novamente!")
print("Senha correta! Acesso Permitido")

# Listas
frutas = ['Maçã','Banana','cereja']

    # Listas de Números
numeros = [1,2,3,4,5]

    # Listas Mista
mista = [1, 'Banana', 3.5 , True]

frutas[2] = 'Laranja'
 
# Adicionar um item a lista
frutas.append('Uva')

# Remover um item específico da lista
frutas.remove('Maçã')
for fruta in frutas:
    print(frutas)

# Adição de listas ou Break 
frutas = []
while True:
    fruta = input("digite uma fruta ou 'sair': ")
    if fruta.lower() =='sair':
      break
    frutas.append(fruta)
# Utilizando o 'for' e o 'in' = for 'VARIÁVEL' in 'LISTA'
print("Lista de frutas: ")
for fruta in frutas:
    print(fruta)

# Utilizando o RANGE (lembrando que a sequência começa a contar a partir do zero "por isso coloquei o '1' ")
for a in range(1, 11):
    print(a)

# Utilizando o While como lista de contador diminuindo 1 ao decorrer
contador = 20
while contador > 0:
    print (contador)
    contador -= 1
print("Feliz Aniversário! ")



import math

num = 16
print(math.sqrt(num))