from tkinter import messagebox
import re

def exibir_mensagem(resultado, msg_sucesso, msg_erro):
    if resultado:
        messagebox.showinfo("Sucesso!", msg_sucesso)
    else:
        messagebox.showerror("Erro!", msg_erro)
        

def calcular_proximo_nome(funcionarios):
    # funcionarios pode ser lista de objetos Funcionario ou lista de dicts
    nomes = []
    for e in funcionarios:
        if isinstance(e, dict):
            nomes.append(str(e.get('nome', '')).strip())
        else:
            nomes.append(str(getattr(e, 'nome', '')).strip())

    # tenta extrair números no final do nome e incrementar
    numeros = []
    for n in nomes:
        m = re.search(r'(\d+)$', n)
        if m:
            numeros.append(int(m.group(1)))

    if numeros:
        return str(max(numeros) + 1)   # se nomes forem '1','2','3' -> retorna next como string

    # senão: gera 'funcionario1', 'funcionario2', ... garantindo nome único
    i = 1
    while True:
        candidato = f'funcionario{i}'
        if candidato not in nomes:
            return candidato
        i += 1
