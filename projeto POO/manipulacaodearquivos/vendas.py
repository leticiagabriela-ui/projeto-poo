import json 
import os 
from models.vendas import Venda
import utils as ut

CAMINHO_ARQUIVO = "data/vendas.json"


def carregar_vendas():
    if not os.path.exists(CAMINHO_ARQUIVO):
        return []
    with open(CAMINHO_ARQUIVO, "r", encoding="utf-8") as arquivo:
        return [Venda(**dados) for dados in json.load(arquivo)]

    
def salvar_vendas(lista):
    try:
        dados = [venda.to_dict() for venda in lista]
        
        f = open(CAMINHO_ARQUIVO, "w")
        json.dump(dados, f, indent=4)
            
        return True
    except Exception as e:
        print(e)
        return False
def buscar_venda_por_nome(venda):  
    try:  
        vendas = carregar_vendas()
        for l in vendas:
            if l.nome == venda:
                return l
    except Exception as e:
        print(e)
        return None
    
def Cadastrar_venda(venda):
    try:
        vendas = carregar_vendas()
        proximo_nome = ut.calcular_proximo_nome(vendas)
        venda.id = proximo_nome
        vendas.append(venda )
        return salvar_vendas(vendas), venda
    except Exception as e:
        print(f"Erro ao adicionar venda: {e}")
        return None

def atualizar_venda(venda_nova):
    vendas = carregar_vendas()
    for i, v in enumerate(vendas):
        if v.nome == venda_nova.nome:  # critério: mesmo nome
            vendas[i] = venda_nova
            salvar_vendas(vendas)
            return True
    return False


def remover_venda_por_nome(nome):
    try:
        vendas = carregar_vendas()
        novas_vendas = [f for f in vendas if f.nome.lower() != nome.lower()]
        return salvar_vendas(novas_vendas)
    except Exception as e:
        print(f"Erro ao remover venda por nome: {e}")
        return False

def buscar_venda(nome):
    try:
        nome = nome.strip().lower()
        vendas = carregar_vendas()
        for venda in vendas:
            print(f"Comparando '{venda.nome.strip().lower()}' com '{nome}'")  
            if venda.nome.strip().lower() == nome:
                return venda
    except Exception as e:
        print(f"Erro ao buscar venda: {e}")
    return None

def carregar_preco(caminho_arquivo='data/vendas.json'):
    if not os.path.exists(caminho_arquivo):
        return []

    try:
        with open(caminho_arquivo, 'r', encoding='utf-8') as arquivo:
            vendas = json.load(arquivo)
            precos = [flor.get('preco', 0) for flor in vendas]
            return precos
    except Exception as e:
        print(f"Erro ao carregar preços: {e}")
        return []

def carregar_tipo_flores(caminho_arquivo='data/flor.json'):
    with open(caminho_arquivo, 'r', encoding='utf-8') as f:
        return json.load(f)
