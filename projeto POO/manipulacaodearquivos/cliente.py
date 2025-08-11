import json
import os
from models.cliente import Cliente
import utils as ut

CAMINHO_ARQUIVO = "data/cliente.json"

def carregar_clientes():
    lista_clientes = []
    try:
        if not os.path.exists(CAMINHO_ARQUIVO):
            return lista_clientes
        f = open(CAMINHO_ARQUIVO, "r")
        clientes = json.load(f)
        for a in clientes:
            obj_cliente = Cliente(**a)
            lista_clientes.append(obj_cliente)
        return lista_clientes
    except Exception as e:
        print(e)

def salvar_clientes(lista):
    try:
        dados = [cliente.to_dict() for cliente in lista]
        f = open(CAMINHO_ARQUIVO, "w")
        json.dump(dados, f, indent=4)
            
        return True
    except Exception as e:
        print(e)
        return False

def adicionar_cliente(cliente):
    try:
        # carrega a lista atual de clientes
        clientes = carregar_clientes()
       
        clientes.append(cliente)
                
        # salva a nova lista no arquivo
        return salvar_clientes(clientes)
    except Exception as e:
        print(e)
        return None
    
def buscar_cliente_por_nome(nome):  
    clientes = carregar_clientes()
    for a in clientes:
        if a.nome == nome:
            return a
    return None
    
def atualizar_cliente(cliente):
    try:
        clientes = carregar_clientes()
        for idx, a in enumerate(clientes):
            if a.nome == cliente.nome:
                clientes[idx] = cliente
                salvar_clientes(clientes)
                return True
    except Exception as e:
        print(e)
        return False
    
def remover_cliente(id):
    pass

def buscar_quantidade_por_id():
    pass