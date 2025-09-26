import os

# Lista para armazenar os dados das pessoas
pessoas = []

# Função para limpar o terminal
def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

# Função para adicionar uma nova pessoa
def adicionar_pessoa():
    limpar_tela()
    try:
        idade = int(input("Digite a idade: "))
        sexo = input("Digite o sexo (M/F): ").strip().upper()
        salario = float(input("Digite o salário: R$ "))

        pessoa = {
            'idade': idade,
            'sexo': sexo,
            'salario': salario
        }

        pessoas.append(pessoa)
    except ValueError:
        print("Dados inválidos. Tente novamente.")
    input("\nPressione ENTER para continuar...")  # Espera antes de limpar

# Função para exibir os resultados
def exibir_resultados():
    limpar_tela()

    if not pessoas:
        print("Nenhuma pessoa cadastrada.")
    else:
        salarios = [p['salario'] for p in pessoas]
        idades = [p['idade'] for p in pessoas]

        media_salario = sum(salarios) / len(salarios)
        maior_idade = max(idades)
        menor_idade = min(idades)

        mulheres_acima_5000 = sum(
            1 for p in pessoas if p['sexo'] == 'F' and p['salario'] >= 5000
        )

        print(f"Média salarial do grupo: R$ {media_salario:.2f}")
        print(f"Maior idade do grupo: {maior_idade} anos")
        print(f"Menor idade do grupo: {menor_idade} anos")
        print(f"Mulheres com salário >= R$ 5.000,00: {mulheres_acima_5000}")

    input("\nPressione ENTER para voltar ao menu...")

# Loop principal com o menu
while True:
    limpar_tela()
    print("MENU")
    print("1 - Adicionar pessoa")
    print("2 - Exibir resultados")
    print("3 - Sair")
    
    opcao = input("Escolha uma opção: ")

    if opcao == '1':
        adicionar_pessoa()
    elif opcao == '2':
        exibir_resultados()
    elif opcao == '3':
        limpar_tela()
        print("Encerrando o programa...")
        break
    else:
        print("Opção inválida. Tente novamente.")
        input("Pressione ENTER para continuar...")
