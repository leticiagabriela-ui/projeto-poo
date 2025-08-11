import tkinter as tk
from tkinter import ttk, messagebox
import manipulacaodearquivos.flor as f
import manipulacaodearquivos.funcionario as ff
import manipulacaodearquivos.cliente as c
from models.vendas import Venda
import manipulacaodearquivos.vendas as mal
import  utils as ut

class janelaatualizarvenda:
  def __init__(self, janela,flor):
        self.janela = janela
        self.flor = flor
        self.frame = tk.Frame(janela, width=420, height=350)
        self.frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        label_nome = tk.Label(self.frame, text="Nome da Flor:")
        label_nome.grid(row=0, column=0, sticky='E', padx=5, pady=5)

        self.entrada_nome = tk.Entry(self.frame)
        self.entrada_nome.grid(row=0, column=1, sticky='W', padx=5, pady=5)

        label_tipo = tk.Label(self.frame, text="Tipo:")
        label_tipo.grid(row=1, column=0, sticky='E', padx=5, pady=5)

        self.entrada_tipo = tk.Entry(self.frame)
        self.entrada_tipo.grid(row=1, column=1, sticky='W', padx=5, pady=5)

        label_preco = tk.Label(self.frame, text="Preço:")
        label_preco.grid(row=2, column=0, sticky='E', padx=5, pady=5)

        self.entrada_preco = tk.Entry(self.frame)
        self.entrada_preco.grid(row=2, column=1, sticky='W', padx=5, pady=5)

        label_quantidade = tk.Label(self.frame, text="Quantidade:")
        label_quantidade.grid(row=3, column=0, sticky='E', padx=5, pady=5)

        self.entrada_quantidade = tk.Entry(self.frame)
        self.entrada_quantidade.grid(row=3, column=1, sticky='W', padx=5, pady=5)

        label_data = tk.Label(self.frame, text="Data da venda:")
        label_data.grid(row=4, column=0, sticky='E', padx=5, pady=5)

        self.entrada_data = tk.Entry(self.frame)
        self.entrada_data.grid(row=4, column=1, sticky='W', padx=5, pady=5)


        if flor:
            self.entrada_nome.insert(0, flor.nome)
            self.entrada_tipo.insert(0, flor.tipo)
            self.entrada_preco.insert(0, flor.preco)
            self.entrada_quantidade.insert(0,flor.quantidade)
            self.entrada_data.insert(0,flor.data)

        botao = tk.Button(self.frame, text="Salvar", command=self.atualizar_venda)
        botao.grid(row=5, column=0, padx=5, pady=5, columnspan=2)
        
        
    
  def reset_nomes(self):
       self.nomes = mal.carregar_vendas_nomes()
       nomes = [autor.nome for autor in self.nomes]
       return nomes
    
        
  def reset_preco(self):
        self.preco = mal.carregar_preco()
        precos = [preco for preco in self.preco]
        return precos
        
  
  def limpar_campos(self):
        self.entrada_quantidade.delete(0,'end')
        self.entrada_tipo.delete(0, 'end')
        self.entrada_nome.delete(0, 'end')
        self.entrada_preco.delete(0,'end')
        self.entrada_data.delete(0,'end')

  def atualizar_venda(self):
        nome = self.entrada_nome.get()
        tipo = self.entrada_tipo.get()
        preco = self.entrada_preco.get()
        quantidade = self.entrada_quantidade.get()
        data = self.entrada_data.get()
       
        nova_venda = Venda(nome, tipo, preco, quantidade,data)
        
        resultado = mal.atualizar_venda(nova_venda)

        ut.exibir_mensagem(resultado, "Venda atualizada com sucesso!", "Erro ao atualizar venda.")