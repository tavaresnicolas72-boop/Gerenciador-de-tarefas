# gerenciador_tarefas.py

tarefas = []

while True:
    print("\n=== GERENCIADOR DE TAREFAS ===")
    print("1 - Adicionar tarefa")
    print("2 - Listar tarefas")
    print("3 - Remover tarefa")
    print("4 - Sair")



    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        tarefa = input("Digite a tarefa: ")
        tarefas.append(tarefa)
        print("Tarefa adicionada!")

    elif opcao == "2":
        if not tarefas:
            print("Nenhuma tarefa cadastrada.")
        else:
            print("\nTarefas:")
            for i, tarefa in enumerate(tarefas, start=1):
                print(f"{i}. {tarefa}")

    elif opcao == "3":
        if not tarefas:
            print("Não há tarefas para remover.")
        else:
            for i, tarefa in enumerate(tarefas, start=1):
                print(f"{i}. {tarefa}")

            try:
                indice = int(input("Número da tarefa para remover: "))
                removida = tarefas.pop(indice - 1)
                print(f"Tarefa '{removida}' removida.")
            except (ValueError, IndexError):
                print("Opção inválida.")

    elif opcao == "4":
        print("Encerrando...")
        break

    else:
        print("Opção inválida.")