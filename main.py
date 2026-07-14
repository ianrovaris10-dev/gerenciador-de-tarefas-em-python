tarefas = []

def adicionar_tarefa():
    tarefa = input("Digite a nova tarefa: ")
    tarefas.append(tarefa)
    print("Tarefa adicionada com sucesso!")

def listar_tarefas():
    if len(tarefas) == 0:
        print("Nenhuma tarefa cadastrada!")
    else:
        print("\n--- Suas tarefas ---")
        for i in range(len(tarefas)):
            print(f"{i + 1} - {tarefas[i]}")
        print("--------------------")

def editar_tarefa():
    listar_tarefas()
    if len(tarefas) == 0:
        return
    numero = int(input("Digite o número da tarefa que deseja editar: "))
    if numero < 1 or numero > len(tarefas):
        print("Número inválido!")
        return
    nova_tarefa = input("Digite o novo texto da tarefa: ")
    tarefas[numero - 1] = nova_tarefa
    print("Tarefa editada com sucesso!")

def excluir_tarefa():
    listar_tarefas()
    if len(tarefas) == 0:
        return
    numero = int(input("Digite o número da tarefa que deseja excluir: "))
    if numero < 1 or numero > len(tarefas):
        print("Número inválido!")
        return
    tarefa_removida = tarefas[numero - 1]
    tarefas.pop(numero - 1)
    print(f"Tarefa '{tarefa_removida}' removida com sucesso!")

def menu():
    while True:
        print("\n=== Gerenciador de Tarefas ===")
        print("1 - Adicionar tarefa")
        print("2 - Editar tarefa")
        print("3 - Listar tarefas")
        print("4 - Excluir tarefa")
        print("5 - Sair")
        print("========================")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            adicionar_tarefa()
        elif opcao == "2":
            editar_tarefa()
        elif opcao == "3":
            listar_tarefas()
        elif opcao == "4":
            excluir_tarefa()
        elif opcao == "5":
            print("Saindo... Até logo!")
            break
        else:
            print("Opção inválida! Digite um número de 1 a 5.")

menu()
