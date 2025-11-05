while True:
    try:
        numero1 = float(input("Digite um Número: \n"))
        numero2 = float(input("Digite outro Número: \n"))
    except ValueError:
        print("Você digitou um valor inválido. Por favor, digite apenas números.\n")
        continue  # volta ao início do laço

    print("""
        1. Soma
        2. Subtração
        3. Multiplicação
        4. Divisão
    """)

    escolha = input("Digite sua escolha (1/2/3/4): ")

    if escolha == "1":
        resultado = numero1 + numero2
        print(f"A soma dos números é: {resultado}")
    elif escolha == "2":
        resultado = numero1 - numero2
        print(f"A subtração dos números é: {resultado}")
    elif escolha == "3":
        resultado = numero1 * numero2
        print(f"A multiplicação dos números é: {resultado}")
    elif escolha == "4":
        if numero2 != 0:
            resultado = numero1 / numero2
            print(f"A divisão dos números é: {resultado}")
        else:
            print("Erro: divisão por zero.")
    else:
        print("Escolha inválida.")

    repetir = input("\nDeseja fazer outra operação? (s para sim / qualquer outra tecla para sair): ")
    if repetir.lower() != "s":
        print("Encerrando a calculadora. Até mais!")
        break
