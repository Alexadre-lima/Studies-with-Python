nome_do_jogo ="Super mario"
fase_atual = 1

def mostrar_status():
    #global nome_do_jogo
    nome_do_jogo = "Battlefield 6"
    print(f"(Dentro) Rodando o jogo: {nome_do_jogo}")
    print(f"Você está na fase: {fase_atual}")
    return nome_do_jogo

nome_do_jogo = mostrar_status()
print(f"(Fora) Rodando o jogo: {nome_do_jogo}")