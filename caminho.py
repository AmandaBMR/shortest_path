# Importação de bibliotecas necessárias
import pandas as pd               # Para manipulação de dados e leitura do Excel
import networkx as nx             # Para criação e manipulação de grafos
import matplotlib.pyplot as plt   # Para gerar e salvar a visualização do grafo
from openpyxl import load_workbook # Para manipular arquivos Excel
from openpyxl.drawing.image import Image # Para inserir imagens no Excel

# Definição dos arquivos usados no processo
arquivo_excel = 'CMC_Metro_Lisboa.xlsx'  # Arquivo Excel com a matriz de adjacência
arquivo_estacoes = 'Estaçoes.txt'        # Arquivo de texto com os nomes das estações
imagem_grafo = 'grafo.png'               # Nome do arquivo para salvar a imagem do grafo

# Carregar a matriz de adjacência do arquivo Excel
# - Usamos o pandas para ler as colunas e linhas específicas da matriz
matriz_adjacencia = pd.read_excel(
    arquivo_excel,
    sheet_name=0,             # Primeira aba do Excel
    header=None,              # Sem cabeçalho
    usecols="C:AZ",           # Somente colunas C a AZ
    skiprows=57,              # Pular as primeiras 57 linhas (começar da linha 58)
    nrows=50                  # Ler 50 linhas (correspondentes às estações)
).values.tolist()             # Converte o DataFrame para lista de listas

# Carregar os nomes das estações a partir do arquivo de texto
# - Cada linha do arquivo representa uma estação
with open(arquivo_estacoes, 'r', encoding='utf-8') as f:
    estacoes = [linha.strip() for linha in f]  # Remove espaços extras ao final de cada linha

# Criar o grafo direcionado usando a matriz de adjacência
G = nx.DiGraph()  # Inicializa um grafo direcionado (as arestas têm direção)
for i in range(len(matriz_adjacencia)):
    for j in range(len(matriz_adjacencia[i])):
        # Se o valor na matriz for 1, adiciona uma conexão (aresta) entre as estações i e j
        if matriz_adjacencia[i][j] == 1:
            G.add_edge(estacoes[i], estacoes[j])

# Gerar e salvar a visualização do grafo
plt.figure(figsize=(10, 8))  # Define o tamanho da imagem
plt.title("Grafo do Caminho Mais Curto", fontsize=16, fontweight='bold')  # Título do grafo
nx.draw(
    G,
    with_labels=True,         # Mostra os nomes das estações nos nós
    node_color="skyblue",     # Cor dos nós (estações)
    node_size=500,            # Tamanho dos nós
    font_size=8,              # Tamanho da fonte dos rótulos
    font_weight="bold",       # Fonte em negrito
    edge_color="gray",        # Cor das arestas (conexões)
    arrows=True,              # Exibe setas para indicar a direção das conexões
    arrowstyle='->',          # Estilo das setas
    arrowsize=12              # Tamanho das setas
)
plt.savefig(imagem_grafo)     # Salva a imagem do grafo
plt.close()                   # Fecha a figura para liberar memória

# Inserir a imagem gerada no arquivo Excel
workbook = load_workbook(arquivo_excel)  # Abre o arquivo Excel existente
sheet = workbook.active                  # Seleciona a aba ativa (normalmente a primeira)
sheet._images.clear()                    # Remove imagens anteriores, se existirem
sheet.add_image(Image(imagem_grafo), "BD59")  # Insere a imagem na célula BD59
workbook.save(arquivo_excel)             # Salva as alterações no arquivo Excel

