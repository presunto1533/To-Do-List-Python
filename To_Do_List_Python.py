# comeco #

lista_tarefas = []

tarefas = input("Oque quer estudar?:\n"
          "1 - Estudar Python\n"
          "2 - Estudar Ingles\n"
          "3 - Estudar Espanhol\n")

if tarefas == "1":
    lista = "Estudar Python"
elif tarefas == "2":
    lista = "Estudar Ingles"
elif tarefas == "3":
    lista = "Estudar Espanhol"
else:
    print("Nenhuma tarefa selecionada!")

acao = input(f"Voce escolheu: {lista} \n1 - Adicionar na lista\n2 - Ver lista\n0 - Sair: ")

if acao == "1":
    print("Tarefa adicionada com sucesso!")
    lista_tarefas.append(lista)
elif acao == "2":
    print(lista_tarefas)
else:
    print("Voce saiu das tarefas")
    exit()
print("Suas Tarefas:", lista_tarefas)
      
# loop - while #

rodando = True

while rodando:
    acao_menu = input("Oque Deseja fazer agora?: \n1 - Adicionar\n2 - Finalizar\n3 - Ver lista\n")
    if acao_menu == "1":
       final = input("Oque quer estudar?:\n"
          "1 - Estudar Python\n"
          "2 - Estudar Ingles\n"
          "3 - Estudar Espanhol\n")
       
       if final == "1":
          estudo = "Estudar Python"
       elif final == "2":
          estudo = "Estudar Ingles"
       elif final == "3":
          estudo = "Estudar Espanhol"
          lista_tarefas.append(estudo)
       else:
           print("Nenhuma opção escolhida!")
           rodando = False
       
    elif acao_menu == "2":
       print("Tarefas finalizadas com sucesso! Suas Tarefas: ", lista_tarefas)
       rodando = False
    elif acao_menu == "3":
      print(f"Sua lista: {lista_tarefas}")
