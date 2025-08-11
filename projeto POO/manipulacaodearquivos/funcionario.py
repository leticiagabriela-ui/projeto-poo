import json
import os
from models.funcionario import Funcionario
import utils as ut

CAMINHO_ARQUIVO = "data/funcionario.json"

def ler_arquivo(nome, mode):
    f = open(nome, mode)
    return f

def carregar_funcionarios():
    lista_funcionarios = []
    try:
        if not os.path.exists(CAMINHO_ARQUIVO):
            return lista_funcionarios

        with open(CAMINHO_ARQUIVO, 'r', encoding='utf-8') as f:
            conteudo = f.read().strip()
            if not conteudo:
                return lista_funcionarios
            dados = json.loads(conteudo)
            for e in dados:
                # dá suporte a chave 'função' ou 'funcao'
                funcao = e.get('funcao') if 'funcao' in e else e.get('função')
                obj = Funcionario(e.get('nome'), e.get('cpf'), funcao)
                lista_funcionarios.append(obj)
        return lista_funcionarios
    except Exception as ex:
        print("Erro carregar_funcionarios:", ex)
        return []

def buscar_funcionario_por_nome(nome):
    try:
        Funcionarios = carregar_funcionarios()
        print(f"Funcionários carregados: {[f.nome for f in Funcionarios]}")
        nome_proc = nome.strip().lower()
        for funcionario in Funcionarios:
            if funcionario.nome.strip().lower() == nome_proc:
                return funcionario
        return None
    except Exception as e:
        print(f"Erro na busca de funcionário: {e}")
        return None


def salvar_funcionarios(funcionarios):
    try:
        with open("data/funcionario.json", "w", encoding="utf-8") as arquivo:
            json.dump([f.to_dict() for f in funcionarios], arquivo, ensure_ascii=False, indent=4)
        return True
    except:
        return False

    
def adicionar_funcionario(novo_funcionario):
     funcionarios = carregar_funcionarios() or []
     funcionarios.append(novo_funcionario)
     return salvar_funcionarios(funcionarios)

def buscar_funcionario_por_nome(nome):
    try:
        Funcionarios = carregar_funcionarios()
        for funcionario in Funcionarios:
            if funcionario.nome == nome:        
                # se achou uma editora com o nome, retorna a linha completa da editora
                return funcionario
    except:
        # deveria adicionar um arquivo de log para armazenar o erro
        return None
    
def atualizar_funcionario(funcionario):
    try:
        funcionarios = carregar_funcionarios()
        print(f"Funcionarios carregados: {[f.nome for f in funcionarios]}")  # nomes da lista
        for idx, e in enumerate(funcionarios):
            print(f"Comparando {e.nome} com {funcionario.nome}")
            if e.nome == funcionario.nome:
                print("Funcionário encontrado. Atualizando...")
                funcionarios[idx] = funcionario
                salvar_funcionarios(funcionarios)
                print("Atualização salva com sucesso.")
                return True
        print("Funcionário não encontrado para atualizar.")
        return False
    except Exception as e:
        print("Erro ao atualizar funcionário:", e)
        return False


def remover_funcionario(nome):
    try:
        Funcionarios = carregar_funcionarios()
        novos_funcionarios = []
        for e in Funcionarios:
            if e.nome != nome:
                novos_funcionarios.append(e)
        return salvar_funcionarios(novos_funcionarios)
    except Exception as e:
        print(e)
        return False
    
