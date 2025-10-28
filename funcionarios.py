funcionarios = []

def adicionar_funcionario():
    nome = input("Digite o nome do funcionário: ")
    cargo = input("Digite o cargo do funcionário: ")
    salario = float(input("Digite o salário do funcionário: "))

    funcionario = {
        "nome": nome,
        "cargo": cargo,
        "salario": salario
    }

    funcionarios.append(funcionario)
    print(f"\n Funcionário '{nome}' adicionado com sucesso!\n")

def listar_funcionarios():
    if not funcionarios:
        print(" Nenhum funcionário cadastrado.\n")
        return
    
    print("=== LISTA DE FUNCIONÁRIOS ===")
    for i, f in enumerate(funcionarios, start=1):
        print(f"{i}. Nome: {f['nome']} | Cargo: {f['cargo']} | Salário: R${f['salario']:.2f}")
    print()

def buscar_funcionario():
    nome_busca = input("Digite o nome do funcionário que deseja buscar: ")
    encontrado = False

    for f in funcionarios:
        if f["nome"].lower() == nome_busca.lower():
            print(f"\n Funcionário encontrado:")
            print(f"Nome: {f['nome']}")
            print(f"Cargo: {f['cargo']}")
            print(f"Salário: R${f['salario']:.2f}\n")
            encontrado = True
            break

    if not encontrado:
        print(" Funcionário não encontrado.\n")

def calcular_media_salarial():
    if not funcionarios:
        print(" Nenhum funcionário cadastrado para calcular a média.\n")
        return

    total_salarios = sum(f["salario"] for f in funcionarios)
    media = total_salarios / len(funcionarios)
    print(f" Média salarial dos funcionários: R${media:.2f}\n")

def menu():
    while True:
        print("=== MENU PRINCIPAL ===")
        print("1. Adicionar funcionário")
        print("2. Listar funcionários")
        print("3. Buscar funcionário por nome")
        print("4. Calcular média salarial")
        print("5. Sair")

        opcao = input("Escolha uma opção: ")
        print()

        if opcao == "1":
            adicionar_funcionario()
        elif opcao == "2":
            listar_funcionarios()
        elif opcao == "3":
            buscar_funcionario()
        elif opcao == "4":
            calcular_media_salarial()
        elif opcao == "5":
            print(" Encerrando o programa. Até logo!")
            break
        else:
            print(" Opção inválida. Tente novamente.\n")

menu()
