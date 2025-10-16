# Controle de Tarefas de Desenvolvimento
# Peça ao usuário quantas tarefas ele precisa realizar hoje.
# Com um for, exiba “Tarefa X concluída” até todas estarem finalizadas.

n = int(input("Quantas tarefas hoje? "))
for i in range(1, n+1):
    print(f"Tarefa {i} concluída")
