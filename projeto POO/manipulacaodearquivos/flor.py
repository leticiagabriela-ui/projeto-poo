import json
import os
from models.flor import Flor  
import utils as ut

CAMINHO_ARQUIVO_FLOR = "data/flor.json"


def carregar_flores_nomes():
    lista_flores = []
    try:
        if not os.path.exists(CAMINHO_ARQUIVO_FLOR):
            return lista_flores
        with open(CAMINHO_ARQUIVO_FLOR, "r") as f:
            flores = json.load(f)
        return [Flor(**f) for f in flores]
    except Exception as e:
        print(f"Erro ao carregar flores: {e}")
        return lista_flores
    
def salvar_flores(lista):
    try:
        dados = [flor.to_dict() for flor in lista]
        
        f = open(CAMINHO_ARQUIVO_FLOR, "w")
        json.dump(dados, f, indent=4)
            
        return True
    except Exception as e:
        print(e)
        return False

    
def buscar_flor_por_nome(nome):  
    try:  
        flores = carregar_flores_nomes()
        for l in flores:
            if l.nome == nome:
                return l
    except Exception as e:
        print(e)
        return None
    
def Cadastrar_flor(flor):
    try:
        flores = carregar_flores_nomes()
        proximo_nome = ut.calcular_proximo_nome(flores)
        flor.id = proximo_nome
        flores.append(flor)
        return salvar_flores(flores), flor
    except Exception as e:
        print(f"Erro ao adicionar flor: {e}")
        return None


def atualizar_flor(nova_flor, caminho_arquivo='data/flor.json'):
    try:
        with open(caminho_arquivo, 'r', encoding='utf-8') as arquivo:
            flores = json.load(arquivo)
    except FileNotFoundError:
        flores = []

    # Percorre a lista para encontrar a flor pelo nome
    atualizou = False
    for i, flor in enumerate(flores):
        if flor.get('nome') == nova_flor.nome:
            flores[i] = nova_flor.to_dict()
            atualizou = True
            break

    if not atualizou:
        flores.append(nova_flor.to_dict())  # Se não achar, adiciona como nova

    with open(caminho_arquivo, 'w', encoding='utf-8') as arquivo:
        json.dump(flores, arquivo, indent=4, ensure_ascii=False)

    return atualizou

def remover_flor_por_nome(nome):
    try:
        flores = carregar_flores_nomes()
        novas_flores = [f for f in flores if f.nome.lower() != nome.lower()]
        return salvar_flores(novas_flores)
    except Exception as e:
        print(f"Erro ao remover flor por nome: {e}")
        return False

def buscar_flor(nome):
    try:
        flores = carregar_flores_nomes()
        for flor in flores:
            if flor.nome.lower() == nome.lower():
                return flor
    except Exception as e:
        return None


def carregar_preco(caminho_arquivo='data/flor.json'):
    if not os.path.exists(caminho_arquivo):
        return []

    try:
        with open(caminho_arquivo, 'r', encoding='utf-8') as arquivo:
            flores = json.load(arquivo)
            precos = [flor.get('preco', 0) for flor in flores]
            return precos
    except Exception as e:
        print(f"Erro ao carregar preços: {e}")
        return []

def carregar_tipo_flores(caminho_arquivo='data/flor.json'):
    with open(caminho_arquivo, 'r', encoding='utf-8') as f:
        return json.load(f)

def buscar_tipo_por_nome(nome_busca, caminho_arquivo='data/flor.json'):
    flores = carregar_tipo_flores(caminho_arquivo='data/flor.json')
    for flor in flores:
        if flor.get('nome', '').lower() == nome_busca.lower():
            return flor.get('tipo')
    return None
        