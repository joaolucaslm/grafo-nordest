# Análise de Fronteiras Terrestres do Nordeste Brasileiro

Um programa que analisa as relações de fronteiras terrestres entre os 9 estados do nordeste brasileiro usando algoritmos de busca em grafos.

## Como Funciona

O programa implementa:
- **Representação de Grafo**: Lista de adjacência com Bag (estrutura de dados genérica)
- **DFS (Depth-First Search)**: Busca em profundidade para encontrar caminhos
- **BFS (Breadth-First Search)**: Busca em largura para encontrar caminhos mais curtos

## Execução

```bash
python main.py
```

## Interação

O programa solicitará:
1. **Estado de Origem**: Digite o nome de um estado (ex: "maranhao", "ceara", "bahia", etc.)
2. **Estado de Destino**: Digite o nome de um estado de destino

**Dica**: Você pode digitar os nomes com ou sem acentos (ex: "maranhao" ou "maranhão")

## Respostas Fornecidas

Para cada consulta, o programa responde:

1. **É possível sair de X e chegar a Y?**
   - Verifica se existe caminho entre os dois estados

2. **Caminho encontrado pela DFS**
   - Mostra um caminho válido usando busca em profundidade
   - Pode não ser o caminho mais curto

3. **Caminho encontrado pela BFS**
   - Mostra um caminho válido usando busca em largura
   - Garante o caminho mais curto

4. **Quantidade de estados alcançáveis**
   - Indica quantos estados são acessíveis a partir do estado de origem

5. **Ordem de visita dos estados (DFS)**
   - Lista a sequência em que os estados foram visitados na busca em profundidade

6. **Ordem de visita dos estados (BFS)**
   - Lista a sequência em que os estados foram visitados na busca em largura

## Estruturas de Dados Utilizadas

- **Graph**: Grafo não-direcionado com lista de adjacência
- **Bag**: Estrutura genérica para armazenar adjacências
- **Stack**: Pilha para armazenar caminhos (DFS)
- **Queue**: Fila para armazenar caminhos (BFS)
- **LinkedList**: Implementação de lista ligada

## Arquivo de Dados

O arquivo `dados/nordeste.txt` contém:
- Lista dos 9 estados do Nordeste
- Relações de fronteiras terrestres entre eles

Formato:
```
estado1
estado2
...
estadoN

01: 02 03
02: 01
03: 01 04
...
```

## Exemplo de Uso

```
Digite o estado de ORIGEM: maranhao
Digite o estado de DESTINO: ceara

======================================================================
RESULTADOS: De MARANHÃO para CEARA
======================================================================

[1] É possível sair de maranhão e chegar a ceara?
    SIM

[2] Caminho encontrado pela DFS:
    maranhão -> piaui -> ceara

[3] Caminho encontrado pela BFS:
    maranhão -> piaui -> ceara

[4] Quantidade de estados alcancaveis a partir de maranhão:
    9 estado(s) de 9

[5] Ordem de visita dos estados (DFS):
    maranhão, piaui, ceara, rio grande do norte, paraiba, pernambuco, alagoas, sergipe, bahia

[6] Ordem de visita dos estados (BFS):
    maranhão, piaui, ceara, bahia, rio grande do norte, paraiba, pernambuco, alagoas, sergipe
```

## Estados Disponíveis

1. Maranhão
2. Piauí
3. Ceará
4. Rio Grande do Norte
5. Paraíba
6. Pernambuco
7. Alagoas
8. Sergipe
9. Bahia
