def main():
    pokemon = iniciar_jogo(nome_do_save)
    andar = 0
    while(true):
    if novo_andar(andar):
        andar++
        nova_base()
        salvar(nome_do_save, andar, pokemon)
    else:
        Conversa(Fim_de_jogo)

def iniciar_jogo(nome_do_save):
    pokemon = selecionar_pokemon_lv1() # Retorna um objeto Pokemon
    Conversa(0)
    criar_save(nome_do_save)
    return pokemon
    
def novo_andar(level):
    if not Batalhar(level):
        return false
    # Cada level tem uma conversa
    Conversa(level)
    if not Batalhar(level):
        return false
    count = 1
    if desafiar_proximo_pokemon:
        # Se o player continuar se arriscando e enganjando em mais batalhas, o level das batalhas aumenta, o que aumenta a recompensa, mas também aumenta o risco
        novo_level = level+random(0-count)
        if not Batalhar(novo_level):
        return false
    return true
    
def Batalhar(level):
    #Escolhe um pokemon viável do nível permitido: caterpie aparece no primeiro andar, mas butterfree so aparece no 4º
    inimigo = random_pokemon(level)
    # ve se você começa atacando ou se é o inimigo
    start = random_start()
    if not start:
        inimigo.atacar(pokemon)
        if not pokemon.vivo
            return False
            if start:
    while(True):
        # Ataque do  personagem
        switch:
            case atacar:
                pokemon.atacar(inimigo)
                if not inimigo.vivo
                    return true
            case usar_item:
                pokemon.usar_item()
            case fugir:
                carteira = carteira/2 
                return true # retorna vivo, mas perde metade do dinheiro
        
        # Ataque do inimigo
        inimigo.atacar(pokemon)
        if not pokemon.vivo
            return False
            if start:


def nova_base():
    switch menu:
        case vendedor:
            switch item:
                case pocao:
                    bolsa += pocao
                    carteira -= preco pocao
                case conversar:
                    Conversar(vendedor)
                case sair:
                    voltar_pro_menu
        case descansar:
            pokemon.hp_max()
        case continuar_caminho
            return 