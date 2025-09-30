print("bot sobre half life 2 🤖")
print("Digite 'Sair' para encerrar a conversa.\n")

while True:
    pergunta=input("Você: ").strip().lower()

    if pergunta=="sair":
        print("🤖: Até mais! Boa jogatina 👋")
        break

    #Respostas pré-definidas
    elif "lançamento" in pergunta or "lançado" in pergunta:
        print("🤖: O jogo foi lançado em 16 de novembro de 2004 na Steam para Windows. \nDepois foi adaptado para Xbox (2005), Xbox 360, PlayStation 3, macOS, Linux e dispositivos Android.\n")


    elif "história"  in pergunta:
        print("🤖: A história de Half-Life 2 se passa em novembro de 2020, aproximadamente 20 anos após os eventos de Half-Life (1998) \nIsso se confirma a partir de diálogos e documentos dentro do jogo\n")



    elif "posso" in pergunta or "sem" in pergunta or "ter jogado o primeiro jogo" in pergunta:
        print("🤖: Sim! Você pode,apesar do jogo fazer diversas referências ao primeiro, \nele possui uma narrativa que é auto explicativa\n")


    elif "melhores" in pergunta or "armas" in pergunta:
        print("🤖: As mais populares e eficazes dentro do jogo são:\nPistola de Gravidade (Gravity Gun)\n \nEscopeta (Shotgun)\n \nArco de Combate (Crossbow)\n \nPulse Rifle\n")

    elif "adequado" in pergunta or "iniciantes" in pergunta:
        print("🤖:Sim, Half-Life 2 é considerado muito acessível para iniciantes. O jogo possui uma curva de aprendizado suave, \ntutoriais integrados à narrativa e mecânicas intuitivas.\n")


    else:
        print("🤖: Humm.. não entendi. Minha biblioteca abrange: \nlançamento\nquando se passa a história\nPosso jogar Half-Life 2 sem ter jogado o primeiro jogo?\nMelhores armas do jogo\nHalf-Life 2 é adequado para iniciantes em jogos de tiro?.")

        