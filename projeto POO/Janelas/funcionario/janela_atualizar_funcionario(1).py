import tkinter as tk
import manipulacaodearquivos.funcionario as mae
import utils as ut
from models.funcionario import Funcionario
        

class Janelaatualizarfuncionario:
    def __init__(self, janela, funcionario):
        self.funcionario = funcionario
        self.frame = tk.Frame(janela, width=420, height=350)
        self.frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        label_nome = tk.Label(self.frame, text="Nome: ")
        label_nome.grid(row=0, column=0, sticky='E', padx=5, pady=5)

        self.entrada_nome = tk.Entry(self.frame)
        self.entrada_nome.grid(row=0, column=1, sticky='W', padx=5, pady=5)
        self.entrada_nome.insert(0, funcionario.nome)
        self.entrada_nome.focus()

        label_cpf = tk.Label(self.frame, text="CPF: ")
        label_cpf.grid(row=1, column=0, sticky='E', padx=5, pady=5)
        
        self.entrada_cpf = tk.Entry(self.frame)
        self.entrada_cpf.grid(row=1, column=1, sticky='W', padx=5, pady=5)
        self.entrada_cpf.insert(0, funcionario.cpf)

        label_funcao = tk.Label(self.frame, text="Função: ")
        label_funcao.grid(row=1, column=0, sticky='E', padx=5, pady=5)
        
        self.entrada_funcao = tk.Entry(self.frame)
        self.entrada_funcao.grid(row=1, column=1, sticky='W', padx=5, pady=5)
        self.entrada_funcao.insert(0, funcionario.funcao)


        botao = tk.Button(self.frame, text="Atualizar", command=self.atualizar_funcionario)
        botao.grid(row=4, column=0, padx=5, pady=5, columnspan=2)
               
        
    def limpar_campos(self):
        self.entrada_nome.delete(0 ,'end')
        self.entrada_cpf.delete(0 ,'end')
        self.entrada_funcao.delete(0 ,'end')


    def atualizar_funcionario(self):
        # recupera dados digitados na tela
        nome = self.entrada_nome.get()
        cpf = self.entrada_cpf.get()
        funcao = self.entrada_funcao.get()
                      
        # cria objeto da classe Editora
        novo_funcionario = Funcionario(nome, cpf, funcao,self.funcionario.id)
        
        # envia o objeto para ser atualizado no arquivo
        resultado = mae.atualizar_funcionario(novo_funcionario)
        
        # exibe mensagem de sucesso ou falha
        ut.exibir_mensagem(resultado, "Funcionario atualizado com sucesso!", "Erro ao atualizar funcionario.")
        
        # limpa os campos do formulario
        self.limpar_campos()
        
        self.frame.destroy()