# main.py

from models.carro import Carro

def menu():
    print("\n=== SISTEMA DE CADASTRO DE CARROS ===")
    print("1 - Cadastrar carro")
    print("2 - Listar carros")
    print("0 - Sair")
    return input("Escolha uma opção: ")

def escolher_marca():
    print("\nEscolha a marca:")
    print("1 - Fiat")
    print("2 - Chevrolet")
    print("3 - Volkswagen")

    opcao = input("Opção: ")

    match opcao:
        case "1": return "Fiat"
        case "2": return "Chevrolet"
        case "3": return "Volkswagen"
        case _: 
            print("Opção inválida, usando 'Desconhecida'")
            return "Desconhecida"

while True:
    opcao = menu()

    if opcao == "1":
        print("\n--- CADASTRAR CARRO ---")

        marca = escolher_marca()
        modelo = input("Modelo: ")

        # Validação do ano
        while True:
            ano = input("Ano: ")
            if ano.isdigit():
                break
            print("Ano inválido! Digite apenas números.")

        carro = Carro(marca, modelo, ano)
        carro.salvar_carro()

        print("Carro salvo com sucesso!")

    elif opcao == "2":
        print("\n--- LISTA DE CARROS ---")

        lista = Carro("", "", "").carregar_dados()

        if not lista:
            print("Nenhum carro cadastrado ainda.")
        else:
            for c in lista:
                print(f"{c['marca']} - {c['modelo']} - {c['ano']}")

    elif opcao == "0":
        print("Saindo...")
        break

    else:
        print("Opção inválida!")
