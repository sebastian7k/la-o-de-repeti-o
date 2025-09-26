import os

familias = []
def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')
def adicionar_familia():
    limpar_tela()
    try:
        salario = float(input("Digite o salario da fmailia: R$ "))
        filhos = int(input("Digite o numero de filhos "))

        familia = {
            'salario': salario, 
            'filhos': filhos
        }

        familias.append(familia)
        print("\nFamilia adicionada com sucesso!")
    except ValueError:
        print("Entrada invalida. Tente novamente.")
    input("\nPressione ENTER pra continuar. . .")
def exibir_resultados():
    limpar_tela()
    if not familias:
        print("nehuma familia foi cadastrada.")
    else:
        total_familias = len(familias)
        total_salario = sum(f['salario']for f in familias)
        total_filhos = sum(f['filhos'] for f in familias) 
        maior_salario = max(f['salario'] for f in familias)
        menor_salario = min(f['salario'] for f in familias)

        media_salario = total_salario / total_familias
        media_filhos = total_filhos / total_familias

        print(f"Total de fámilias que responderam: {total_familias}")
        print(f"Média do sálario da população: {media_salario:.2f}")
        print(f"Média do número de filhos: {media_filhos:.2f}")   
        print(f"Maior salário: R$ {maior_salario:.2f}")
        print(f"Menor salário R$ {menor_salario:.2f}")
    input("n\Pressione ENTER pra sair . . .")

    #loop principal
while True:
    limpar_tela()
    print("MENU")
    print("1 - Adicionar família")
    print("2 - Sair e exibir resultados")

    opcao = input("Escolha uma opção: ")

    if opcao == '1':
        adicionar_familia()
    elif opcao == '2':
        exibir_resultados()
        break
    else:
        print("Opção inválida.")
        input("Pressione ENTER para continuar...")