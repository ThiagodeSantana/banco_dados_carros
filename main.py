# main.py

from models.carro import Carro

def menu():
    print("\n=== SISTEMA DE CADASTRO DE CARROS ===")
    print("1 - Cadastrar carro")
    print("2 - Listar carros")
    print("0 - Sair")
    return input("Escolha uma opção: ")

def escolher_marca():
    """Menu para escolher a marca com números."""
    print("\n--- ESCOLHA A MARCA ---")
    print("1 - Fiat")
    print("2 - Chevrolet")
    print("3 - Volkswagen")
    opcao = input("Opção: ")
    
    if opcao == "1":
        return "Fiat"
    elif opcao == "2":
        return "Chevrolet"
    elif opcao == "3":
        return "Volkswagen"
    else:
        print("Opção inválida! Tente novamente.")
        return escolher_marca()  # Recursão simples para repetir se inválido

def escolher_modelo(marca):
    """Menu para escolher o modelo baseado na marca."""
    print(f"\n--- ESCOLHA O MODELO PARA {marca.upper()} ---")
    
    if marca == "Fiat":
        print("1 - Uno")
        print("2 - Argo")
        print("3 - Mobi")
        opcao = input("Opção: ")
        if opcao == "1":
            return "Uno"
        elif opcao == "2":
            return "Argo"
        elif opcao == "3":
            return "Mobi"
        else:
            print("Opção inválida!")
            return escolher_modelo(marca)
    
    elif marca == "Chevrolet":
        print("1 - Onix")
        print("2 - Cruze")
        print("3 - Tracker")
        opcao = input("Opção: ")
        if opcao == "1":
            return "Onix"
        elif opcao == "2":
            return "Cruze"
        elif opcao == "3":
            return "Tracker"
        else:
            print("Opção inválida!")
            return escolher_modelo(marca)
    
    elif marca == "Volkswagen":
        print("1 - Gol")
        print("2 - Polo")
        print("3 - T-Cross")
        opcao = input("Opção: ")
        if opcao == "1":
            return "Gol"
        elif opcao == "2":
            return "Polo"
        elif opcao == "3":
            return "T-Cross"
        else:
            print("Opção inválida!")
            return escolher_modelo(marca)
    
    else:
        return   # Não deveria chegar aqui, mas por segurança

def validar_ano():
    """Valida o ano: deve ser apenas números e um ano plausível."""
    ano = input("Ano: ")
    while not ano.isdigit() or int(ano) < 1900 or int(ano) > 2100:  # Exemplo: anos entre 1900 e 2100
        print("Ano inválido! Digite apenas números (ex.: 2023).")
        ano = input("Ano: ")
    return int(ano)  # Retorna como inteiro para facilitar uso futuro

while True:
    opcao = menu()

    if opcao == "1":
        print("\n--- CADASTRAR CARRO ---")
        
        # Escolher marca via menu
        marca = escolher_marca()
        
        # Escolher modelo baseado na marca
        modelo = escolher_modelo(marca)
        
        # Validar ano
        ano = validar_ano()

        # Criar e salvar o carro
        carro = Carro(marca, modelo, ano)
        carro.salvar_carro()

        print("Carro salvo com sucesso!")

    elif opcao == "2":
        print("\n--- LISTA DE CARROS ---")

        lista = Carro("", "", "").carregar_todos()

        if not lista:
            print("Nenhum carro cadastrado ainda. Que tal cadastrar o primeiro?")
        else:
            for c in lista:
                print(f"{c['marca']} - {c['modelo']} - {c['ano']}")

    elif opcao == "0":
        print("Saindo...")
        break

    else:
        print("Opção inválida!")

