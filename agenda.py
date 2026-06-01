contatos = []
contatos_favoritos = []

def visualizar_contatos():
    if not contatos:
        print("Nenhum contato cadastrado.")
        return
    for contato in contatos:
        print(f"📞 {contato['nome']}: {contato['telefone']}")

def adicionar_contato(nome, numero):
    contato = {"nome": nome, "telefone": numero}
    contatos.append(contato)
    print(f"Contato salvo com sucesso!")

def editar_contato():
    visualizar_contatos()
    nome = input("Digite o nome do contato que deseja editar: ")
    for contato in contatos:
        if contato["nome"] == nome:
            campo = input("O que deseja editar? (nome/telefone): ")
            if campo == "nome":
                contato["nome"] = input("Digite o novo nome: ")
                print("Nome atualizado com sucesso!")
            elif campo == "telefone":
                contato["telefone"] = input("Digite o novo telefone: ")
                print("Telefone atualizado com sucesso!")
            else:
                print("Opção inválida.")
            return
    print("Contato não encontrado.")

def favoritar_contato():
    visualizar_contatos()
    nome = input("Digite o nome do contato que deseja favoritar: ")
    for contato in contatos:
        if contato["nome"] == nome:
            if contato in contatos_favoritos:
                print("Esse contato já está nos favoritos!")
            else:
                contatos_favoritos.append(contato)
                print("Contato adicionado à lista de favoritos! 🌟")
            return
    print("Contato não encontrado.")

def deletar_favorito():
    if not contatos_favoritos:
        print("Sua lista de favoritos está vazia!")
        return
    for contato in contatos_favoritos:
        print(f"⭐ {contato['nome']}: {contato['telefone']}")
    nome = input("Digite o nome do contato que deseja remover dos favoritos: ")
    for contato in contatos_favoritos:
        if contato["nome"] == nome:
            contatos_favoritos.remove(contato)
            print("Contato removido dos favoritos!")
            return
    print("Contato não encontrado.")

def visualizar_favoritos():
    if not contatos_favoritos:
        print("Você ainda não adicionou nenhum contato em sua lista de favoritos.")
        return
    for contato in contatos_favoritos:
        print(f"⭐ {contato['nome']}: {contato['telefone']}")

def apagar_contato():
    visualizar_contatos()
    nome = input("Digite o nome do contato que deseja apagar: ")
    for contato in contatos:
        if contato["nome"] == nome:
            contatos.remove(contato)
            print("Contato apagado com sucesso!")
            return
    print("Contato não encontrado.")

while True:
    print("\n1. Visualizar contatos")
    print("2. Adicionar contato")
    print("3. Editar contato")
    print("4. Marcar contato como favorito")
    print("5. Desmarcar contato como favorito")
    print("6. Visualizar contatos favoritos")
    print("7. Deletar contato")

    escolha = int(input("\nQual opção deseja escolher? "))

    if escolha == 1:
        visualizar_contatos()
    elif escolha == 2:
        nome = input("Digite o nome do contato: ")
        numero = input("Digite o número do contato: ")
        adicionar_contato(nome, numero)
    elif escolha == 3:
        editar_contato()
    elif escolha == 4:
        favoritar_contato()
    elif escolha == 5:
        deletar_favorito()
    elif escolha == 6:
        visualizar_favoritos()
    elif escolha == 7:
        apagar_contato()
    else:
        print("Opção inválida. Digite um número de 1 a 7.")