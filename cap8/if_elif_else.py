def menu():
    print("Menu:")
    print("1. Calcular o quadrado de um número")
    print("2. Calcular o fatorial de um número")
    print("3. Sair do programa")

while True:
    menu()
    opcao = input("Escolha uma opção (1/2/3): ")

    if opcao == '1':
        num = float(input("Digite um número: "))
        print(f"O quadrado de {num} é {num ** 2}\n")
    elif opcao == '2':
        n = int(input("Digite um número inteiro não-negativo: "))
        if n < 0:
            print("Fatorial não definido para números negativos.\n")
        else:
            fatorial = 1
            for i in range(2, n+1):
                fatorial *= i
            print(f"O fatorial de {n} é {fatorial}\n")
    elif opcao == '3':
        print("Saindo do programa.")
        break
    else:
        print("Opção inválida. Tente novamente.\n")