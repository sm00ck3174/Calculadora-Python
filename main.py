primeiro_txt = "DIGITE O PRIMEIRO NÚMERO PARA"
segundo_txt = "DIGITE O SEGUNDO NÚMERO PARA"

while True:
    print("---- CALCULADORA ---")
    print("[1] SOMAR")
    print("[2] DIMINUIR") 
    print("[3] MULTIPLICAR")
    print("[4] DIVIDIR")
    print("---- ESCOLHA A OPERAÇÃO ----")

    try:
        escolha = int(input(""))

        if escolha == 1:
            primeiro_num = int(input(f"{primeiro_txt} SOMAR: "))
            segundo_num = int(input(f"{segundo_txt} SOMAR: "))
            resposta = primeiro_num + segundo_num
            print(f"A SOMA DE {primeiro_num} COM {segundo_num} É {resposta}")

        elif escolha == 2:
            primeiro_num = int(input(f"{primeiro_txt} DIMINUIR: "))
            segundo_num = int(input(f"{segundo_txt} DIMINUIR: "))
            resposta = primeiro_num - segundo_num
            print(f"A SUBTRAÇÃO DE {primeiro_num} POR {segundo_num} É {resposta}")

        elif escolha == 3:
            primeiro_num = int(input(f"{primeiro_txt} MULTIPLICAR: "))
            segundo_num = int(input(f"{segundo_txt} MULTIPLICAR: "))
            resposta = primeiro_num * segundo_num
            print(f"A MULTIPLICAÇÃO DE {primeiro_num} POR {segundo_num} É {resposta}")

        elif escolha == 4:
            primeiro_num = int(input(f"{primeiro_txt} DIVIDIR: "))
            segundo_num = int(input(f"{segundo_txt} DIVIDIR: "))

            if segundo_num == 0:
                print("ERRO: Não é possível dividir por zero.")
                continue

            resposta = primeiro_num / segundo_num
            print(f"A DIVISÃO DE {primeiro_num} POR {segundo_num} É {resposta}")

        else:
            print("Opção inválida! Escolha um número entre 1 e 4.")
            continue  

        break  

    except ValueError:
        print("Entrada inválida! Por favor, digite apenas números.")
