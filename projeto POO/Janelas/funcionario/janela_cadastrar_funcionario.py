import tkinter as tk
from tkinter import messagebox
import manipulacaodearquivos.funcionario as mae
import utils as ut
from models.funcionario import Funcionario


class JanelaCadastrofuncionario:
    def __init__(self, janela):
        self.frame = tk.Frame(janela, width=420, height=350)
        self.frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        label_nome = tk.Label(self.frame, text="Nome: ")
        label_nome.grid(row=0, column=0, sticky='E', padx=5, pady=5)

        self.entrada_nome = tk.Entry(self.frame)
        self.entrada_nome.grid(row=0, column=1, sticky='W', padx=5, pady=5)
        self.entrada_nome.focus()

        label_cpf = tk.Label(self.frame, text="CPF: ")
        label_cpf.grid(row=1, column=0, sticky='E', padx=5, pady=5)
        
        self.entrada_cpf = tk.Entry(self.frame)
        self.entrada_cpf.grid(row=1, column=1, sticky='W', padx=5, pady=5)

        label_funcao = tk.Label(self.frame, text="Função: ")
        label_funcao.grid(row=2, column=0, sticky='E', padx=5, pady=5)
        
        self.entrada_funcao = tk.Entry(self.frame)
        self.entrada_funcao.grid(row=2, column=1, sticky='W', padx=5, pady=5)


        botao = tk.Button(self.frame, text="Salvar", command=self.cadastrar_funcionario)
        botao.grid(row=3, column=0, padx=5, pady=5, columnspan=2)


    def limpar_campos(self):
        self.entrada_nome.delete(0 ,'end')
        self.entrada_cpf.delete(0 ,'end')
        self.entrada_funcao.delete(0 ,'end')
        self.entrada_nome.focus()
        

    def cadastrar_funcionario(self):
        # recupera dados digitados na tela
        nome = self.entrada_nome.get()
        cpf = self.entrada_cpf.get()
        funcao = self.entrada_funcao.get()

        if not nome or not cpf or not funcao:
            messagebox.showwarning("Atenção", "Preencha todos os campos!")
            return

        
        # cria objeto da classe Editora
        novo_funcionario = Funcionario (nome, cpf, funcao)

        # envia o objeto para ser salvo no arquivo
        resultado = mae.adicionar_funcionario(novo_funcionario)
        
        if resultado == True or resultado == "sucesso": 
           messagebox.showinfo("Sucesso", "Funcionário adicionado com sucesso!")
        else:
          messagebox.showerror("Erro", "Erro ao adicionar funcionário.")

        # limpa os campos do formulario
        self.limpar_campos()