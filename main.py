from depth_first_paths import DepthFirstPaths
from breadth_first_paths import BreadthFirstPaths
from stack import Stack
from queue import Queue
from graph import Graph
import unicodedata


def remove_acentos(texto):
    """Remove acentos de uma string"""
    nfkd = unicodedata.normalize('NFKD', texto)
    return ''.join([c for c in nfkd if not unicodedata.combining(c)])


def load_nordeste_data(filename):
    """
    Carrega dados do arquivo nordeste.txt
    Retorna: (lista_estados, mapa_estado->indice, grafo)
    """
    with open(filename, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    # Parse dos estados (primeiras linhas até linha vazia)
    estados = []
    idx = 0
    while idx < len(lines):
        line = lines[idx].strip()
        if line == "":
            idx += 1
            break
        estados.append(line)
        idx += 1
    
    # Criar mapa estado -> índice (com normalização para acentos)
    estado_para_indice = {}
    for i, estado in enumerate(estados):
        # Versão com acentos
        estado_para_indice[estado.lower()] = i
        # Versão sem acentos
        estado_sem_acento = remove_acentos(estado).lower()
        estado_para_indice[estado_sem_acento] = i
    
    # Criar grafo
    g = Graph(len(estados))
    
    # Parse das arestas
    while idx < len(lines):
        line = lines[idx].strip()
        if line:
            partes = line.split(':')
            if len(partes) == 2:
                v = int(partes[0].strip()) - 1  # Converter de 1-indexed para 0-indexed
                adjacentes = [int(x.strip()) - 1 for x in partes[1].split()]
                for w in adjacentes:
                    if v < w:  # Evitar adicionar a mesma aresta duas vezes
                        g.add_edge(v, w)
        idx += 1
    
    return estados, estado_para_indice, g


def format_path(path, estados):
    """Converte um caminho (Stack de índices) para string de nomes de estados"""
    if path is None:
        return None
    
    path_list = []
    for idx in path:
        path_list.append(estados[int(idx)])
    return " -> ".join(path_list)


def format_visit_order(visit_order, estados):
    """Converte ordem de visita para nomes de estados"""
    return ", ".join(estados[int(idx)] for idx in visit_order)


def main():
    print("=" * 70)
    print("ANÁLISE DE FRONTEIRAS TERRESTRES DO NORDESTE BRASILEIRO")
    print("=" * 70)
    print()
    
    # Carregar dados
    estados, estado_para_indice, g = load_nordeste_data('dados/nordeste.txt')
    
    print("Estados carregados:")
    for i, estado in enumerate(estados):
        print(f"  {i+1}. {estado.capitalize()}")
    print()
    
    # Entrada do usuário
    while True:
        print("-" * 70)
        origem_nome = input("Digite o estado de ORIGEM (ou 'sair' para encerrar): ").strip().lower()
        
        if origem_nome == 'sair':
            print("\nPrograma encerrado.")
            break
        
        # Normalizar entrada
        origem_nome_normalizado = remove_acentos(origem_nome)
        
        if origem_nome_normalizado not in estado_para_indice:
            print("[ERRO] Estado não encontrado. Tente novamente.")
            continue
        
        destino_nome = input("Digite o estado de DESTINO: ").strip().lower()
        
        # Normalizar entrada
        destino_nome_normalizado = remove_acentos(destino_nome)
        
        if destino_nome_normalizado not in estado_para_indice:
            print("[ERRO] Estado não encontrado. Tente novamente.")
            continue
        
        origem_idx = estado_para_indice[origem_nome_normalizado]
        destino_idx = estado_para_indice[destino_nome_normalizado]
        
        # Usar o nome correto para exibir
        origem_display = estados[origem_idx]
        destino_display = estados[destino_idx]
        
        print()
        print("=" * 70)
        print(f"RESULTADOS: De {origem_display.upper()} para {destino_display.upper()}")
        print("=" * 70)
        print()
        
        # 1. Verificar se há caminho (alcançabilidade)
        dfs = DepthFirstPaths(g, origem_idx)
        tem_caminho = dfs.has_path_to(destino_idx)
        
        print(f"[1] É possível sair de {origem_display} e chegar a {destino_display}?")
        print(f"    {'SIM' if tem_caminho else 'NAO'}")
        print()
        
        if tem_caminho:
            # 2. Caminho encontrado por DFS
            print(f"[2] Caminho encontrado pela DFS:")
            caminho_dfs = format_path(dfs.path_to(destino_idx), estados)
            print(f"    {caminho_dfs}")
            print()
            
            # 3. Caminho encontrado por BFS
            bfs = BreadthFirstPaths(g, origem_idx)
            print(f"[3] Caminho encontrado pela BFS:")
            caminho_bfs = format_path(bfs.path_to(destino_idx), estados)
            print(f"    {caminho_bfs}")
            print()
            
            # 4. Quantos estados são alcançáveis?
            alcancaveis = dfs.count_reachable()
            print(f"[4] Quantidade de estados alcancaveis a partir de {origem_display}:")
            print(f"    {alcancaveis} estado(s) de {len(estados)}")
            print()
            
            # 5. Ordem de visita da DFS
            print(f"[5] Ordem de visita dos estados (DFS):")
            ordem_dfs = format_visit_order(dfs.visit_order, estados)
            print(f"    {ordem_dfs}")
            print()
            
            # 6. Ordem de visita da BFS
            print(f"[6] Ordem de visita dos estados (BFS):")
            ordem_bfs = format_visit_order(bfs.visit_order, estados)
            print(f"    {ordem_bfs}")
            print()
        else:
            print("[!] Como nao ha caminho entre os dois estados, as outras perguntas")
            print("    nao se aplicam neste caso.")
            print()


if __name__ == '__main__':
    main()
