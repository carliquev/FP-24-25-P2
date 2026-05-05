# Fundamentos da Programação 2024/25
# Orbito-n - Projeto 2
# Carlota Vicente - Outubro 2024

#2.1
#TAD posicao
#Representação interna: tuplo de 2 elementos (str, int)

#cria posicao: str x int --> posicao
#obtem_pos_col: posicao --> str
#obtem_pos_lin: posicao --> int
#eh_posicao: universal --> booleano
#posicoes_iguais: posicao x posicao --> booleano
#posicao_para_str: posicao --> str
#str_para_posicao: str --> posicao
#col_para_i: str --> int
#col_i_para_str: int --> str
#eh_posicao_valida: posicao x int --> booleano
#obtem_posicoes_adjacentes: posicao x int x booleano --> tuplo
#ordena_posicoes: tuplo x int --> tuplo

#Construtor
def cria_posicao(col, lin):
    """
    cria posicao: str x int --> posicao
    
    Recebe uma string e um inteiro correspondentes à coluna col e à linha lin e devolve uma posicao correspondente.
    """
    #validação de argumentos
    if type(col)!= str or len(col)!=1 or ord(col) < ord("a") or ord(col) > ord("j") or type(lin)!= int or lin>10 or lin<1:
        raise ValueError("cria_posicao: argumentos invalidos")
    
    #cria a posição como um tuplo de 2 elementos
    return (col,lin)

#Seletores
def obtem_pos_col(p):
    """
    obtem_pos_col: posicao --> str
    
    Devolve a coluna col da posicao p.
    """
    #extrai a coluna (primeiro elemento do tuplo p)
    return p[0]

def obtem_pos_lin(p):
    """
    obtem_pos_lin: posicao --> int
    
    Devolve a linha lin da posicao p.
    """
    #extrai a linha (segundo elemento do tuplo p)
    return p[1]

#Reconhecedor
def eh_posicao(arg):
    """
    eh_posicao: universal --> booleano
    
    Devolve True caso o seu argumento seja um TAD posicao e False em caso contrario.
    """
    #validação de argumntos
    if type(arg)!=tuple or len(arg)!=2 or type(arg[0])!=str or len(arg[0])!=1 or ord(arg[0]) < ord("a")\
        or ord(arg[0]) > ord("j") or type(arg[1])!= int or arg[1]>10 or arg[1]<1:
            return False
        
    return True

#Teste
def posicoes_iguais(p1, p2):
    """
    posicoes_iguais: universal x universal --> booleano
    
    Devolve True apenas se p1 e p2 são posições e são iguais, e False caso contrario.
    """
    #verifica se ambos os argumentos são posições válidas
    if not eh_posicao(p1) or not eh_posicao(p2):
        return False
    
    #verifica se coluna e linha são iguais para ambas as posições
    if obtem_pos_col(p1)==obtem_pos_col(p2) and obtem_pos_lin(p1)==obtem_pos_lin(p2):
        return True
    
    return False

#Transformador
def posicao_para_str(p):
    """
    posicao_para_str: posicao --> str
    
    Devolve a cadeia de caracteres que representa o seu argumento, como mostrado nos exemplos.
    """
    #transforma a linha da posição p numa cadeia de caracteres e concatena-a com a coluna
    pos_str = obtem_pos_col(p)+str(obtem_pos_lin(p))
        
    return pos_str

def str_para_posicao(s):
    """
    str_para_posicao: str --> posicao
    
    Devolve a posição representada pelo seu argumento.
    """
    #cria um tuplo usando o primeiro elemento como coluna e o restante da string convertido para int como linha    
    return (s[0], int(s[1:]))

def col_para_i(col):
    """
    col_para_i: str --> int
    
    Função auxiliar que devolve o índice da coluna.
    """
    #converte a coluna de uma str para o inteiro que corresponde ao seu índice
    col_i = ord(col)-ord("a")
    
    return col_i

def col_i_para_str(col_i):
    """
    col_i_para_str: int --> str
    
    Função auxiliar que devolve a letra da coluna a partir do seu índice
    """
    #converte o índice de coluna para uma letra
    col = chr(col_i+ord("a"))
    
    return col

#Funções de alto nível: posicoes    
def eh_posicao_valida(p,n):
    """
    eh_posicao_valida: posicao x int --> booleano
    
    Devolve True se p é uma posição válida dentro do tabuleiro de Orbito-n e False caso contrário.
    """
    #validação de argumentos
    if not eh_posicao(p) or type(n)!= int or n<2 or n >5:
        return False
    
    #converte a coluna para índice
    col_i = col_para_i(obtem_pos_col(p))
    #ajusta a linha para começar em 0 (converte para índice)
    lin_i = obtem_pos_lin(p)-1
    #define o valor máximo permitido para o comprimento de cada linha/coluna
    max_val = 2*n
    
    #verifica se os índices de coluna e linha estão dentro dos limites do tabuleiro
    if col_i >= max_val or lin_i >= max_val:
        return False
    
    return True

def obtem_posicoes_adjacentes(p, n, d):
    """
    obtem_posicoes_adjacentes: posicao x int x booleano --> tuplo
    
    Devolve um tuplo com as posições do tabuleiro de Orbito-n adjacentes à posicao p se d é True, ou as posições adjacentes ortogonais se d é False.
    """
    
    col = obtem_pos_col(p)
    lin = obtem_pos_lin(p)
    
    #converte a coluna para índice e ajusta a linha para começar em 0 (converte em índice)
    col_i = col_para_i(col)
    lin_i = lin - 1
    
    max_val = 2*n
    
    res = []
    
    # Define os incrementos (coluna, linha) para as direções adjacentes
    # Se 'd' for True, incluem-se também as diagonais
    if d:
        #(coluna, linha)
        #cima, cima+direita, direita, baixo+direita, baixo, baixo+esquerda, esquerda, cima+esquerda
        adjacentes = [(0, -1), (1, -1), (1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1)]
    else: 
        #(coluna, linha)
        #cima, direita, baixo, esquerda
        adjacentes = [(0, -1), (1, 0), (0, 1), (-1, 0)]
    
    #itera pelos incrementos para calcular as novas posições adjacentes
    for incremento_col, incremento_lin in adjacentes:
        new_col_i = col_i + incremento_col
        new_lin_i = lin_i + incremento_lin
        
        #verifica se a nova posição está dentro dos limites do tabuleiro
        if 0 <= new_col_i < max_val and 0 <= new_lin_i < max_val:
            #converte o índice de coluna de volta para uma letra e a linha para string e adiciona à lista
            res.append(cria_posicao((col_i_para_str(new_col_i)), (new_lin_i + 1)),)
    
    return tuple(res)

def ordena_posicoes(t,n):
    """
    ordena_posicoes: tuplo x int --> tuplo
    
    Devolve um tuplo de posições com as mesmas posições de t ordenadas de acordo com a ordem de leitura do tabuleiro de Orbito-n.
    """
    ordem = ()
    
    #n-1 --> índice da primeira linha/coluna da primeira órbita
    #itera por cada orbita a partir da primeira
    for indice in range(n-1, -1, -1):
        
        #índice da coluna e da linha do primeiro elemento da órbita
        col_i = indice
        lin_i = indice
        
        #obtem número da órbita (esta fórmula só se aplica à primeira posição de cada órbita)
        orbita = n-indice
        
        #comprimento máximo da linha/coluna de cada órbita
        comp = 2*orbita
        
        #itera por cada posição dentro dos limites da órbita
        for il in range(0,comp):
            for ic in range(0,comp):
                nova_pos = cria_posicao(col_i_para_str(col_i +ic), lin_i+1 +il)
                
                #adiciona a posição se estiver em t e ainda não estiver na resposta
                if nova_pos in t and nova_pos not in ordem:
                    ordem += (nova_pos,)
    
    return ordem

#TAD pedra
#Representação interna: tuplo de um elemento (str)

#cria_pedra_branca: {} --> pedra
#cria_pedra_preta: {} --> pedra
#cria_pedra_neutra: {} --> pedra
#eh_pedra: universal --> booleano
#eh_pedra_branca: pedra --> booleano
#eh_pedra_preta: pedra --> booleano
#pedras_iguais: universal x universal --> booleano
#pedra_paara_str: pedra --> str
#eh_pedra_jogador: pedra --> booleano
#pedra_para_int: pedra --> int
#verifica_linha_pedras: tabuleiro x posicao x pedra x int --> booleano

#Construtor
def cria_pedra_branca():
    """
    cria_pedra_branca: {} --> pedra
    
    Devolve uma pedra pertencente ao jogador branco.
    """
    #devolve um tuplo representando uma pedra do jogador branco
    return ("O",)

def cria_pedra_preta():
    """
    cria_pedra_preta: {} --> pedra
    
    Devolve uma pedra pertencente ao jogador preto.
    """
    #devolve um tuplo representando uma pedra do jogador preto
    return ("X",)

def cria_pedra_neutra():
    """
    cria_pedra_neutra: {} --> pedra
    
    Devolve uma pedra neutra.
    """
    #devolve um tuplo representando uma pedra neutra
    return (" ",)

#Reconhecedor
def eh_pedra(arg):
    """
    eh_pedra: universal --> booleano
    
    Devolve True caso o seu argumento seja um TAD pedra e False caso contrario.
    """
    #validação de argumntos
    if type(arg)!= tuple or type(arg[0])!= str or arg[0] not in ("O","X"," "):
        return False
    
    return True

def eh_pedra_branca(p):
    """
    eh_pedra_branca: pedra --> booleano
    
    Devolve True caso a pedra p seja do jogador branco e False caso contrário.
    """
    #verifica se a pedra é uma pedra branca
    if p!= ("O",):
        return False
    
    return True

def eh_pedra_preta(p):
    """
    eh_pedra_preta: pedra --> booleano
    
    Devolve True caso a pedra p seja do jogador preto e False caso contrário.
    """
    #verifica se a pedra é uma pedra preta
    if p!= ("X",):
        return False        
    
    return True

#Teste
def pedras_iguais(p1,p2):
    """
    pedras_iguais: universal x universal --> booleano
    
    Devolve True apenas se p1 e p2 são pedras e são iguais.
    """
    #verifica se p1 e p2 são pedras e se são iguais
    if not eh_pedra(p1) or not eh_pedra(p2) or p1!=p2:
        return False
    
    return True

#Transformador
def pedra_para_str(p):
    """
    pedra_para_str: pedra --> str
    
    Devolve a cadeia de caracteres que representa o jogador dono da pedra, isto é, 'O', 'X' ou ' ' para pedras do jogador branco, preto ou neutra, respetivamente.
    """
    #como a pedra é representada por um tuplo de um elemento, devolve-se o elemento (que corresponde ao à str que representa o jogador)
    return p[0]

#Funções de alto nível: pedra
def eh_pedra_jogador(p):
    """
    eh_pedra_jogador: pedra --> booleano
    
    Devolve True caso a pedra p seja de um jogador e False caso contrário.
    """
    #verifica se a pedra é preta ou branca (pedras de jogador)
    if not eh_pedra_preta(p) and not eh_pedra_branca(p):
        return False
    
    return True

def pedra_para_int(p):
    """
    pedra_para_int: pedra --> int
    
    Devolve um inteiro valor 1, -1 ou 0, dependendo se aa pedra é do jogador preto, branco ou neutra, respetivamente.
    """
    if eh_pedra_branca(p):
        return -1
    
    elif eh_pedra_preta(p):
        return 1
    
    else:
        return 0
    
#TAD Tabuleiro
#Repreentação interna: lista de listas (elmentos são pedras)

#cria_tabuleiro_vazio: int --> tabuleiro
#cria_tabuleiro: int x tuplo x tuplo --> tabuleiro
#cria_copia_tabuleiro: tabuleiro --> tabuleiro
#obtem_numero_orbitas: tabuleiro --> int
#obtem_pedra: tabuleiro x posicao --> pedra
#obtem_linha_horizontal: tabuleiro x posicao --> tuplo
#obtem_coluna_vertical: tabuleiro x posicao --> tuplo
#obtem_linhas_diagonais: tabuleiro x posicao --> tuplo x tuplo
#obtem_posicoes_pedra: tabuleiro x pedra --> tuplo
#coloca_pedra: tabuleiro x posicao x pedra --> tabuleiro
#remove_pedra: tabuleiro x posicao --> tabuleiro
#eh_tabuleiro: universal --> booleano
#tabuleiros_iguais: universal x universal --> booleano
#tabuleiro_para_str: tabuleiro --> str
#move_pedra: tabuleiro x posicao x posicao --> tabuleiro
#obtem_orbita: posicao x int --> int
#obtem_posicao_seguinte: tabuleiro x posicao x booleano --> posicao
#roda_tabuleiro: tabuleiro --> tabuleiro

#Construtor
def cria_tabuleiro_vazio(n):
    """
    cria_tabuleiro_vazio: int --> tabuleiro
    
    Devolve um tabuleiro de Orbito com n órbitas, sem posições ocupadas.
    """
    #validação de argumentos
    if type(n)!=int or n<2 or n>5:
        raise ValueError("cria_tabuleiro_vazio: argumento invalido")
    
    #calcula o comprimento das linhas/colunas do tabuleiro
    comp = 2*n
    
    #cria um tabuleiro com n órbitas e com todas as posições ocupadas por pedras neutras
    tab = ((cria_pedra_neutra(),)*comp,)*comp
    
    #converte o tabuleiro para uma lista de listas para facilitar a manipulação
    return list(map(lambda x: list(x), list(tab)))

def cria_tabuleiro(n, tp, tb):
    """
    cria_tabuleiro: int x tuplo x tuplo --> tabuleiro
    
    Devolve um tabuleiro de Orbito com n órbitas, com as posições do tuplo tp ocupadas por pedras pretas e as posições do tuplo tb ocupadas por pedras brancas.
    """
    #calcula o número total de posições no tabuleiro
    num_pos = (2*n)**2
    
    #verifica argumentos
    if type(n)!=int or n<2 or n>5 or type(tp)!= tuple or type(tb)!=tuple or len(tp)>num_pos or len(tb)>num_pos\
        or len(tp)!=len(set(tp)) or len(tb)!=len(set(tb)):
            raise ValueError("cria_tabuleiro: argumentos invalidos")
    
    for posicao in tp:
        #verifica se as posições de tp são válidas e se não há posições repetidas em tp e tb
        if not eh_posicao(posicao) or not eh_posicao_valida(posicao,n) or posicao in tb:
            raise ValueError("cria_tabuleiro: argumentos invalidos")
    
    for posicao in tb:
        #verifica se as posições de tb são válidas
        if not eh_posicao(posicao) or not eh_posicao_valida(posicao,n):
            raise ValueError("cria_tabuleiro: argumentos invalidos")
    
    tab = cria_tabuleiro_vazio(n)
    
    def cria_pedras_tab(posicoes, pedra):
        """
        cria_pedras_tab: tuplo x pedra --> tabuleiro
        
        Coloca pedras no tabuleiro nas posições indicadas.
        """
        #para cada posição no tuplo
        for posicao in posicoes:
            #converte a posição para índices de linha e coluna e coloca a pedra no tabuleiro
            col_i = col_para_i(obtem_pos_col(posicao))
            lin_i = obtem_pos_lin(posicao) - 1
            tab[lin_i][col_i] = pedra
    
    #coloca as pedras pretas e brancas no tabuleiro
    cria_pedras_tab(tp, cria_pedra_preta())
    cria_pedras_tab(tb, cria_pedra_branca())
        
    return tab

def cria_copia_tabuleiro(t):
    """
    cria_copia_tabuleiro: tabuleiro --> tabuleiro
    
    Recebe um tabuleiro e devolve uma cópia do tabuleiro.
    """
    #cria uma cópia do tabuleiro e de cada lista(linha) do tabuleiro
    t_copy = list(map(lambda x:x.copy(), t.copy()))
    
    return t_copy

#Seletores
def obtem_numero_orbitas(t):
    """
    obtem_numero_orbitas: tabuleiro --> int
    
    Devolve o número de órbitas do tabuleiro t.
    """
    #obtem o comprimento de uma linha/coluna
    comp = len(t)
    
    #divide o comprimento por 2 para obter o número de órbitas
    n = comp//2
    
    return n

def obtem_pedra(t, p):
    """
    obtem_pedra: tabuleiro x posicao --> pedra
    
    Devolve a pedra na posição p do tabuleiro t. 
    Se a posição não estiver ocupada, devolve uma pedra neutra.
    """
    col_i = col_para_i(obtem_pos_col(p))
    lin_i = obtem_pos_lin(p)-1
    
    return t[lin_i][col_i]

def obtem_linha_horizontal(t,p):
    """
    obtem_linha_horizontal: tabuleiro x posicao --> tuplo
    
    Devolve o tuplo formado por tuplos de dois elementos correspondentes à posição e o valor de todas as posições da linha horizontal que passa pela posição p, ordenadas da esquerda para a direita.
    """
    
    linha = []
    lin_i = obtem_pos_lin(p)-1
    n = obtem_numero_orbitas(t)
    #comprimento da linha/número de colunas
    comp = 2*n
    
    #para cada coluna do tabuleiro, append posicao e valor das posições que pertencem à linha
    for col_i in range(0, comp):
        #append posicao, valor
        linha.append((cria_posicao(col_i_para_str(col_i), lin_i+1),(t[lin_i][col_i])))
        
    return linha

def obtem_linha_vertical(t,p):
    """
    obtem_linha_vertical: tabuleiro x posicao --> tuplo
    
    Devolve o tuplo formado por tuplos de dois elementos correspondentes à posição e o valor de todas as posições da linha vertical que passa pela posição p, ordenadas de cima para baixo.
    """
    
    coluna = []
    
    #obtêm o índice da coluna de p
    col = obtem_pos_col(p)
    col_i = col_para_i(col)
    
    n = obtem_numero_orbitas(t)
    #comprimento da linha/número de colunas
    comp = 2*n
    
    #para cada linha do tabuleiro, append posicao e valor das posições que pertencem à coluna
    for lin_i in range(comp):
        coluna.append((cria_posicao(col, lin_i+1),(t[lin_i][col_i])))
        
    return tuple(coluna)

def obtem_linhas_diagonais(t, p):
    """
    obtem_linhas_diagonais: tabuleiro x posicao --> tuplo x tuplo
    
    Devolve dois tuplos formados cada um deles por tuplos de dois elementos correspondentes à posição e o valor de todas as posições que formam a diagonal (descendente da esquerda para a direita) e antidiagonal (ascendente da esquerda para a direita) que passam pela posição p, respetivamente.
    """
    
    col_i = col_para_i(obtem_pos_col(p))
    lin_i = obtem_pos_lin(p)-1
    n = obtem_numero_orbitas(t)
    comp = 2*n
    
    #adiciona p às listas (pois p pertence sempre à sua diagonal/antidiagonal)
    diagonal = [(p, t[lin_i][col_i])]
    antidiagonal = [(p, t[lin_i][col_i])]
        
    def adiciona_posicoes(sentido, incremento_col, incremento_lin):
        """
        adiciona_posicoes: tuplo x int x int --> tuplo
        
        Função auxiliar para obter elementos das diagonais.
        """
        for i in range(1, comp):
            #calcula a coluna do novo elemento da diagonal
            nova_col_i = col_i + incremento_col * i
            #calcula a linha do novo elemento da diagonal
            nova_lin_i = lin_i + incremento_lin * i
            #verifica se as coordenadas estão dentro dos limites do tabuleiro
            if 0 <= nova_lin_i < comp and 0 <= nova_col_i < comp:
                nova_posicao = cria_posicao(col_i_para_str(nova_col_i), nova_lin_i + 1)
                novo_valor = t[nova_lin_i][nova_col_i]
                #adiciona a posição e a respetiva pedra à lista correspondente
                sentido.append((nova_posicao, novo_valor))

    #adiciona as posições para cada direção
    #diagonal
    # cálculo da posição da nova entrada de linha menor à linha de p:
    adiciona_posicoes(diagonal, -1, -1)
    # cálculo da posição da nova entrada de linha maior à linha de p:  
    adiciona_posicoes(diagonal, 1, 1)
    #antidiagonal
    # cálculo da posição da nova entrada de linha menor à linha de p:
    adiciona_posicoes(antidiagonal, 1, -1)
    # cálculo da posição da nova entrada de linha maior à linha de p:    
    adiciona_posicoes(antidiagonal, -1, 1)

    #ordena a diagonal de cima para baixo pelas linhas das posições
    diagonal = tuple(sorted(diagonal, key=(lambda x:x[0][1])))
    #ordena a antidiagonal de baixo para cima pelas linhas das posições
    antidiagonal = tuple(sorted(antidiagonal, key=(lambda x:x[0][1]) ,reverse=True))
    
    return diagonal, antidiagonal

def obtem_posicoes_pedra(t, j):
    """
    obtem_posicoes_pedra: tabuleiro x pedra --> tuplo
    
    Devolve o tuplo formado por todas as posições do tabuleiro ocupadas por pedras j (brancas, pedras ou neutras), ordenadas em ordem de leitura do tabuleiro.
    """
    
    posicoes = []
    n = obtem_numero_orbitas(t)
    comp = 2*n
    
    #percorre cada linha e coluna do tabuleiro
    for lin_i in range(comp): #verifica se a pedra j está na linha atual
        if j in t[lin_i]:
            for col_i in range(comp):
                if j == t[lin_i][col_i]: #verifica se a pedra j está na posição
                    posicoes.append(cria_posicao(col_i_para_str(col_i),lin_i + 1),)
                
    return ordena_posicoes(tuple(posicoes), n)

#Modificadores
def coloca_pedra(t, p, j):
    """
    coloca_pedra: tabuleiro x posicao x pedra --> tabuleiro
    
    Modifica destrutivamente o tabuleiro t colocando a pedra j na posição p, e devolve o próprio tabuleiro.
    """
    col_i = col_para_i(obtem_pos_col(p))
    lin_i = obtem_pos_lin(p)-1
    #coloca a pedra j na posição
    t[lin_i][col_i] = j
    
    return t

def remove_pedra(t, p):
    """
    remove_pedra: tabuleiro x posicao --> tabuleiro
    
    Modifica destrutivamente o tabuleiro t removendo a pedra na posição p, e devolve o próprio tabuleiro.
    """
    col_i = col_para_i(obtem_pos_col(p))
    lin_i = obtem_pos_lin(p)-1
    #coloca uma pedra neutra na posição
    t[lin_i][col_i] = (" ",)
    
    return t

#Reconhecedor
def eh_tabuleiro(arg):
    """
    eh_tabuleiro: universal --> booleano
    
    Devolve True caso o o seu argumento seja um TAD tabuleiro e False caso contrário.
    """
    #verifica se o argumento é uma lista (um tabuleiro é uma lista)
    if type(arg)!= list:
        return False
    
    n = obtem_numero_orbitas(arg)
    if n<2 or n>5:
        return False
    
    #itera por cada linha do tabuleiro
    for linha in arg:
        #verifica se cada linha é uma lista e se o número de colunas é igual ao número de linhas
        if type(linha)!=list or len(linha)!=len(arg):
            return False
        #itera sobre cada elemento da linha
        for elem in linha:
            if not eh_pedra(elem):
                return False
            
    return True

#Teste
def tabuleiros_iguais(t1, t2):
    """
    tabuleiros_iguais: universal x universal --> booleano
    
    Devolve True apenas se t1 e t2 forem tabuleiros e forem iguais.
    """
    #verifica se ambos são tabuleiros e se são idênticos
    if not eh_tabuleiro(t1) or not eh_tabuleiro(t2) or t1!=t2:
        return False
    
    return True

#Transformador
def tabuleiro_para_str(t):
    """
    tabuleiro_para_str: tabuleiro --> str
    
    Devolve a cadeia de caracteres que representa o tabuleiro.
    """
    t_str = "    "
    
    n = obtem_numero_orbitas(t)
    #comprimento das linhas (==número de linhas)
    comp = 2*n
    
    #adiciona as letras das colunas ao tabuleiro
    for i in range(comp):
        t_str += col_i_para_str(i)
        if i != comp-1:
            t_str += "   "
        else:
            t_str += "\n"

    #para cada linha adicona o número da linha
    for lin_i in range(comp):
        lin = lin_i +1
        lin_str = f"{lin:02} "
        contralinha = "    "
        #para cada elemento da linha adiciona a pedra correspondente
        for elem_i in range(comp):
            
            pedra = t[lin_i][elem_i]
            lin_str += f"[{pedra_para_str(pedra)}]"
            contralinha += "|"
            
            #adiciona separadores horizontais se não for o último elemento da linha
            if elem_i != comp-1:
                lin_str += "-"
                contralinha += "   "
                
            #adiciona \n se não for a ultima linha    
            else:
                if lin_i != comp-1:
                    lin_str += "\n"
                    contralinha += "\n"
        
        t_str += lin_str
        #adiciona uma contralinha (separadores verticais) se não for a ultima linha
        if lin_i != comp-1:
            t_str += contralinha
            
    return t_str

#Funções de alto nível - tabuleiro
def move_pedra(t, p1, p2):
    """
    move_pedra: tabuleiro x posicao x posicao --> tabuleiro
    
    Modifica destrutivamente o tabuleiro t movendo a pedra da posicao p1 para a posicao p2, e devolve o próprio tabuleiro.
    """
    
    j = obtem_pedra(t, p1)
    t = remove_pedra(t, p1)
    t = coloca_pedra(t, p2, j)
    
    return t

def obtem_orbita(p, n):
    """
    obtem_orbita: posicao x int --> int
    
    Função auxiliar que devolve a órbita a que a posição p pertence.
    """
    col_i = col_para_i(obtem_pos_col(p))
    lin_i = obtem_pos_lin(p)-1
    
    #define índice máximo
    max_i = 2*n-1
    
    #itera por cada orbita existente
    for i in range(n):
        #índices exclusivamente pertencentes à órbita
        indices = (0+i,max_i-i)
        #se a posição pertence a esta órbita
        if col_i in indices or lin_i in indices:
            orbita = n-i
            break
    
    return orbita

def obtem_posicao_seguinte(t, p, s):
    """
    obtem_posicao_seguinte: tabuleiro x posicao x booleano --> posicao
    
    Devolve a posição da mesma órbita que p que se encontra a seguir no tabuleiro t em sentido horário se s for True ou anti-horário se s for False.
    """
    
    n = obtem_numero_orbitas(t)
    orbita = obtem_orbita(p, n)
    col_i = col_para_i(obtem_pos_col(p))
    lin_i = obtem_pos_lin(p)-1
    
    #índice mínimo da órbita
    min_i_orbita = n - orbita
    #indíce maximo da órbita
    max_i_orbita = n + orbita-1
    
    #Determina posições adjacentes de p pertencentes à órbita de p
    pos_adj_ort_orbita = tuple(filter(lambda x: obtem_orbita(x, n)==orbita, obtem_posicoes_adjacentes(p, n, False)))

    #calcula próxima posição para posições da coluna esquerda e linha superior da órbita
    if col_i == min_i_orbita or lin_i == min_i_orbita:
        if s:
            return pos_adj_ort_orbita[0]
        else:
            return pos_adj_ort_orbita[1]
        
    #calcula próxima posição para posições da coluna direita e linha inferior da órbita
    if col_i == max_i_orbita or lin_i == max_i_orbita:
        if s:
            return pos_adj_ort_orbita[1]
        else:
            return pos_adj_ort_orbita[0]
    
def roda_tabuleiro(t):
    """
    roda_tabuleiro: tabuleiro --> tabuleiro
    
    Modifica destrutivamente o tabuleiro t rodando todas as pedras uma posição em sentido horário, e devolve o proprio tabuleiro.
    """
    #obtem posições das pedras pretas
    pos_pretas = obtem_posicoes_pedra(t,cria_pedra_preta())
    #obtem posições das pedras brancas
    pos_brancas = obtem_posicoes_pedra(t,cria_pedra_branca())
    
    novas_posicoes = []

    #itera por cada posição com pedra preta e adiciona à lista de novas posicoes um tuplo constituído pela sua próxima posição e a pedra preta
    for pos in pos_pretas:
        pos_seguinte_p = obtem_posicao_seguinte(t, pos, False)
        novas_posicoes.append((pos_seguinte_p, cria_pedra_preta()))

    #itera por cada posição com pedra branca e adiciona à lista de novas posicoes um tuplo constituído pela sua próxima posição e a pedra branca
    for pos in pos_brancas:
        pos_seguinte_b = obtem_posicao_seguinte(t, pos, False)
        novas_posicoes.append((pos_seguinte_b, cria_pedra_branca()))
    
    #remover todas as pedras originais (pretas e brancas)
    for pos in pos_pretas + pos_brancas:
        remove_pedra(t, pos)
    
    #aplica todas as mudanças no tabuleiro
    for nova_pos, pedra in novas_posicoes:
        coloca_pedra(t, nova_pos, pedra)
    
    return t

def verifica_linha_pedras(t, p, j, k):
    """
    verifica_linha_pedras: tabuleiro x posicao x pedra x int --> booleano
    
    Devolve True se existe pelo menos uma linha (horizontal, vertical ou diagonal) que contenha a posição p com k ou mais pedras consecutivas do jogador com pedras j, e False caso contrário.
    """
    #se na posicao indicada não estiver uma pedra de valor j, é impossivel serem verificadas k linhas de j nessa posicao
    if not pedras_iguais(obtem_pedra(t,p),j):
        return False
    
    j_int = pedra_para_int(j)
    
    #contêm posicao, pedra
    for direcao in ((obtem_linha_horizontal(t, p), obtem_linha_vertical(t,p)) + obtem_linhas_diagonais(t,p)):
       
        #separa o tuplo de tuplos em tuplos de posicoes e pedras (representadas por inteiros)
        direcao_pos = tuple(map(lambda x:x[0], direcao))
        direcao_pedra_int = tuple(map(lambda x:pedra_para_int(x[1]), direcao))
        
        #determina o indice da posicao p em cada direcao
        indice = direcao_pos.index(p)
        
        for i in range(k):
            #cria uma subsequência de comprimento k que inclui p
            #a subsequência desloca-se i posicoes de modo a verificar todas as combinações possíveis
            subseq = direcao_pedra_int[indice-i:indice+k-i]
            if sum(elem for elem in subseq) == k*j_int: #se a soma dos elementos da subsequencia for k*j_int, todos os valores na subsequência serão iguais a jog
                return True
    
    return False

#2.2
def eh_vencedor(t, j):
    """
    eh_vencedor: tabuleiro x pedra --> booleano
    
    Recebe um tabuleiro e uma pedra de jogador e devolve True se existe uma linha completa do tabuleiro de pedras do jogador ou False caso contrário.
    """
    n = obtem_numero_orbitas(t)
    #define k máximo para o tabuleiro
    k_max = 2*n
    
    for pos_j in obtem_posicoes_pedra(t,j):
        #verifica se existe uma linha completa contendo a posição da pedra do jogador
        if verifica_linha_pedras(t, pos_j, j, k_max):
            return True
        
    return False

def vencedor(t):
    """
    vencedor: tabuleiro --> pedra
    
    Função auxiliar que devolve a pedra que venceu o jogo. Se o jogo resultar em empate, devolve uma pedra neutra.
    """
    #verifica se o jogador das pedras brancas vence o jogo
    if eh_vencedor(t, cria_pedra_branca()):
        #verifica se o jogador das pedras pretas vence o jogo
        if eh_vencedor(t, cria_pedra_preta()):
            #empate
            return cria_pedra_neutra()
        else:
            #ganha jogador das pedras brancas
            return cria_pedra_branca()
    
    #verifica se apenas o jogador das pedras pretas vence o jogo
    elif eh_vencedor(t, cria_pedra_preta()):
        #ganha jogador das pedras pretas
        return cria_pedra_preta()
    
    #se ninguém vence o jogo
    else:
        #empate
        return cria_pedra_neutra()
        
def eh_fim_jogo(t):
    """
    eh_fim_jogo: tabuleiro --> booleano
    
    Recebe um tabuleiro e devolve True se o jogo já terminou ou False caso contrário.
    """
    #verifica se o tabuleiro está cheio
    if len(obtem_posicoes_pedra(t,cria_pedra_neutra())) == 0:
        return True
    
    #verifica se um jogador já venceu o jogo
    for j in (cria_pedra_branca(),cria_pedra_preta()):
        if eh_vencedor(t,j):
            return True
    
    return False

def escolhe_movimento_manual(t):
    """
    escolhe_movimento_manual: tabuleiro --> posicao
    
    Recebe um tabuleiro t e permite escolher uma posição livre do tabuleiro onde colocar uma pedra. 
    A função não modifica o seu argumento e devolve a posicao escolhida.
    """
    posicoes_livres = obtem_posicoes_pedra(t, cria_pedra_neutra())
    
    #enquanto posição não for aceite
    while True:
        input_pos = input("Escolha uma posicao livre:")
        #input terá de ter len 2 ou 3
        if len(input_pos) in (2,3):
            #as segundas e terceiras posicoes têm de ser digitos para a função str_para_posicao poder ser aplicada
            if (input_pos[1:]).isdigit():
                #tem de ser posicao livre
                if str_para_posicao(input_pos) in posicoes_livres:
                    return str_para_posicao(input_pos)

def escolhe_movimento_auto_facil(t,j,n, posicoes_livres_o):
    """
    escolhe_movimento_auto_facil: tabuleiro x pedra x int x tuplo --> posicao
    
    Recebe um tabuleiro t, uma pedra j, o núemro de órbitas de t n, e o ordenado tuplo correspondete às posições livres de t.
    Devolve a posição escolhida automaticamente de acordo com a estratégia fácil.
    """
    for pos in posicoes_livres_o:
            t_copy = cria_copia_tabuleiro(t)
            #roda o tabuleiro
            new_t = roda_tabuleiro(t_copy)
            #obtem posicoes adjacentes de pos com o tabuleiro rodado
            adjacentes = obtem_posicoes_adjacentes(obtem_posicao_seguinte(t,pos,False), n, True)

            #verifica se a pedra do jogador está numa posição adjacente
            for pos_adj in adjacentes:
                if j == obtem_pedra(new_t, pos_adj):
                    return pos

    #se nenhuma condição se verificar, retorna a primeira posição livre
    return posicoes_livres_o[0]

def escolhe_movimento_auto_normal(t, j, n, posicoes_livres_o):
    """
    escolhe_movimento_auto_normal: tabuleiro x pedra x int x tuplo --> posicao
    
    Recebe um tabuleiro t, uma pedra j, o núemro de órbitas de t n, e o ordenado tuplo correspondete às posições livres de t.
    Devolve a posição escolhida automaticamente de acordo com a estratégia normal.
    """
    
    #determina a pedra do adversário
    if j == cria_pedra_preta():
        adv = cria_pedra_branca()
    else:
        adv = cria_pedra_preta()

    k_max = 2*n
    
    #pre-rodar o tabuleiro para não o ter de repetir dentro dos for loops
    t_copy_1 = cria_copia_tabuleiro(t)
    t_1_roda = roda_tabuleiro(t_copy_1)
    
    #pre-rodar o tabuleiro 2 vezes para não o ter de repetir dentro dos for loops
    t_copy_2 = cria_copia_tabuleiro(t_1_roda)
    t_2_rodas = roda_tabuleiro(t_copy_2)

    for k in range(k_max, -1, -1):
        #j
        for pos_j in posicoes_livres_o:
            
            #obtem pos_j após o tabuleiro rodar
            new_pos = obtem_posicao_seguinte(t, pos_j, False)
            #roda tabuleiro e adiciona posicao (ajustada para o tabuleiro rodado) ao tabuleiro rodado
            new_t_j = coloca_pedra(cria_copia_tabuleiro(t_1_roda), new_pos, j)
            
            #verifica se essa posição permite ao jogador ter k pedras seguidas numa linha
            if verifica_linha_pedras(new_t_j, new_pos, j, k):
                return pos_j
                
        #adv
        for pos_adv in posicoes_livres_o:
    
            #obtem pos_adv após 2 rotações
            new_pos_adv = obtem_posicao_seguinte(t,obtem_posicao_seguinte(t, pos_adv, False), False)
            
            #roda tabuleiro e adiciona posicao (ajustada para o tabuleiro rodado 2 vezes) ao tabuleiro rodado
            new_t_adv = coloca_pedra(cria_copia_tabuleiro(t_2_rodas), new_pos_adv, adv)
            
            #verifica se essa posição permite ao adversário ter k pedras seguidas numa linha            
            if verifica_linha_pedras(new_t_adv, new_pos_adv, adv, k):
                return pos_adv

def escolhe_movimento_auto(t, j, lvl):
    """
    escolhe_movimento_auto: tabuleiro x pedra x str --> posicao
    
    Recebe um tabuleiro t, uma pedra j e a cadeia de carateres lvl correspondente à estratégia. 
    Devolve a posição escolhida automaticamente de acordo com a estratégia selecionada para o jogador com pedras j.
    """
    
    n = obtem_numero_orbitas(t)
    
    #obtem o tuplo ordenado pela ordem de leitura das posicoes livres de t
    posicoes_livres_o = ordena_posicoes(obtem_posicoes_pedra(t,cria_pedra_neutra()),n)    
    
    #facil
    if lvl == "facil":
        return escolhe_movimento_auto_facil(t, j, n, posicoes_livres_o)
    
    #normal
    if lvl == "normal":
        return escolhe_movimento_auto_normal(t, j, n, posicoes_livres_o)
        

def orbito(n, modo, jog):
    """
    orbito: int x str x str --> int
    
    A função recebe o número de órbitas do tabuleiro, uma cadeia de carateres que representa o modo de jogo, e a representação externa de uma pedra (preta ou branca), e devolve um inteiro identificando o jogador vencedor (1 para preto ou -1 para branco), ou O em caso de empate. 
    O jogo começa sempre com o jogador com pedras pretas desenvolve-se até ao fim do jogo.
    """
    #obtem validade dos argumentos
    if type(n)!= int or n<2 or n>5 or type(modo)!= str or modo not in ('facil','normal','2jogadores')\
        or type(jog)!=str or jog not in ('X', 'O'):
        raise ValueError("orbito: argumentos invalidos")
    
    #determina as pedras de cada jogador, a ordem de jogo e adv
    if jog == 'O':
        j = cria_pedra_branca()
        adv = cria_pedra_preta()
        ordem = (adv, j)
    else: 
        j = cria_pedra_preta()
        adv = cria_pedra_branca()
        ordem = (j, adv)
    
    t = cria_tabuleiro_vazio(n)
    
    #Introdução do jogo
    print(f"Bem-vindo ao ORBITO-{n}.")
    
    #vs computador
    if modo in ('facil','normal'):
        print(f"Jogo contra o computador ({modo}).\nO jogador joga com '{jog}'.")
        print(tabuleiro_para_str(t))
        
        #repete enquanto o jogo não tiver terminado
        while not eh_fim_jogo(t):
            #alterna entre o jogador e o computador
            for player in ordem: 
                if not eh_fim_jogo(t):
                    #turno do jogador
                    if player == j:
                        print("Turno do jogador.")
                        j_pos = escolhe_movimento_manual(t)
                        coloca_pedra(t, j_pos, j)
                        roda_tabuleiro(t)
                        print(tabuleiro_para_str(t))
                        
                    #turno do computador
                    if player == adv:
                        print(f"Turno do computador ({modo}):")
                        adv_pos = escolhe_movimento_auto(t, adv, modo)
                        coloca_pedra(t, adv_pos, adv)
                        roda_tabuleiro(t)
                        print(tabuleiro_para_str(t))
                   
        #como eh_fim_jogo, determina e displays o vencedor
        winner = vencedor(t) #obtem o vencedor
        if winner == j:
            print("VITORIA")
        elif winner == adv:
            print("DERROTA")
        else:
            print("EMPATE")
        
        return pedra_para_int(winner)
    
    #2 jogadores
    elif modo == '2jogadores':
        print("Jogo para dois jogadores.")
        print(tabuleiro_para_str(t))
        
        #repete enquanto o jogo não tiver terminado
        while not eh_fim_jogo(t):
            #alterna entre jogador preto e branco
            for player in ordem:
                if not eh_fim_jogo(t):
                    print(f"Turno do jogador '{pedra_para_str(player)}'.")
                    player_pos = escolhe_movimento_manual(t)
                    coloca_pedra(t, player_pos, player)
                    roda_tabuleiro(t)
                    print(tabuleiro_para_str(t))
        
        
        #como eh_fim_jogo
        winner = vencedor(t) #determina o venecedor
        if winner == cria_pedra_neutra():
            print("EMPATE")
        else:
            print(f"VITORIA DO JOGADOR '{pedra_para_str(winner)}'")
        
        return pedra_para_int(winner)