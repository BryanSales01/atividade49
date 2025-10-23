# Controle de Tarefas de Desenvolvimento
# Peça ao usuário quantas tarefas ele precisa realizar hoje.
# Com um for, exiba “Tarefa X concluída” até todas estarem finalizadas.

tarefas = int(input("Digite quantas tarefas você tem pendente: "))
for i in range(0, tarefas+1):
    print(f"Tarefa {i} concluída.")