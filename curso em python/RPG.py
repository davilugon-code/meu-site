# condição jogo
nome = str(input("Digite seu Nome: "))
print(f"""
        
        
Bem vindo ao jogo, {nome}!

Imagine a cena... Você está voltando sozinho para casa tarde da noite, já era umas 3:00 am 
numa noite gelada e perigosa, Então, de repente você encontra uma cabana e ao lado uma floresta proibida.
Qual você entra? 
        """)
print("1.Ir para a cabana")
print("2.Ir para a floresta")
print("3.Sair do Jogo")

escolha = int(input("qual sua escolha? "))

if escolha == 1:
    print("A casa tem uma espada.")
    print("1.pegar a espada")
    print("2.Ignorar a espada")
    print("3.voltar para a floresta")
    espada = int(input("o que você faz?"))
    if espada == 1:
        print("""o jogador conseguiu uma espada, 
        adicione mais itens ao personagem:""")
        itens = []
        while True:
           item = str(input("Digite um item ou 'Sair'"))
           if item.lower() == 'sair':
               break
           itens.append(item)
        print(f"Lista de Itens: ")
        for item in itens:
            print(item + "Espada")
    elif espada == 2:
        print("seu inventario está vazio")
        vazio = []
        while True:
            acessorio = str(input("Digite coisas ou acessórios que pretende pegar ou 'sair': "))
            if acessorio.lower() == 'sair':
                    break
            vazio.append(acessorio)
            print("Lista de Acessórios: ")
            for acessorio in vazio:
                print(acessorio)
    elif espada == 3:
        print("você voltou para a floresta")
    else:
        print("número inválido")

elif escolha == 2:
    print("""
        
        você está na floresta e está frio""")
    print("1.Deseja pegar um casaco?")
    print("2.Deseja acender uma lareira?")
    print("3.Deseja sair da floresta")
    floresta = int(input("O que você faz?"))
    if floresta == 1:
        print("Você está com o casaco.")
        continuar = int(input("""
        Deseja continuar?
            1. Sim
            2. Não"""))
        if continuar == 1:
            Besta = int(input(""""
            Você continua andando e se depara com uma Besta de 9 caudas.
            O que você faz?
            1. Lutar com o que tem
            2. Correr o mais rápido possível
            3. Sair do jogo      """))
            if Besta == 1:
                print("Parabéns, você derrotou o monstro!")
            elif  Besta == 2:
                print("Você tentou correr mas a Besta te matou. End Game.")
        else:
            print("o jogo acabou.")
    elif floresta == 2:
        print("Você acendeu uma lareira e está aquecido.")
    elif floresta == 3:
        print("Você saiu da floresta.")
elif escolha == 3:
        print("Você saiu do jogo.")