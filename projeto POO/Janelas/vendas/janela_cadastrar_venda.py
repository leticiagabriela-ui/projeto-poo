import tkinter as tk 
from tkinter import messagebox
import utils as ut 
import manipulacaodearquivos.vendas as mae
from models.vendas import Venda

class Janelacadastrovenda:
    def __init__(self, janela):
        self.frame = tk.Frame(janela)
        self.frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        tk.Label(self.frame, text="Nome da Flor:").grid(row=0, column=0, sticky='E', padx=5, pady=5)
        self.entrada_nome = tk.Entry(self.frame)
        self.entrada_nome.grid(row=0, column=1, sticky='W', padx=5, pady=5)

        tk.Label(self.frame, text="Tipo:").grid(row=1, column=0, sticky='E', padx=5, pady=5)
        self.entrada_tipo = tk.Entry(self.frame)
        self.entrada_tipo.grid(row=1, column=1, sticky='W', padx=5, pady=5)

        tk.Label(self.frame, text="Preço:").grid(row=2, column=0, sticky='E', padx=5, pady=5)
        self.entrada_preco = tk.Entry(self.frame)
        self.entrada_preco.grid(row=2, column=1, sticky='W', padx=5, pady=5)

        tk.Label(self.frame, text="Quantidade:").grid(row=3, column=0, sticky='E', padx=5, pady=5)
        self.entrada_quantidade = tk.Entry(self.frame)
        self.entrada_quantidade.grid(row=3, column=1, sticky='W', padx=5, pady=5)

        tk.Label(self.frame, text="Data:").grid(row=4, column=0, sticky='E', padx=5, pady=5)
        self.entrada_data = tk.Entry(self.frame)
        self.entrada_data.grid(row=4, column=1, sticky='W', padx=5, pady=5)

        botao = tk.Button(self.frame, text="Salvar", command=self.cadastrar_venda)
        botao.grid(row=5, column=0, padx=5, pady=10, columnspan=2)

    def limpar_campos(self):
        self.entrada_nome.delete(0, 'end')
        self.entrada_tipo.delete(0, 'end')
        self.entrada_preco.delete(0, 'end')
        self.entrada_quantidade.delete(0, 'end')
        self.entrada_data.delete (0,'end')
        self.entrada_nome.focus()

    def cadastrar_venda(self):
        nome = self.entrada_nome.get().strip()
        tipo = self.entrada_tipo.get().strip()
        preco = self.entrada_preco.get().strip()
        quantidade = self.entrada_quantidade.get().strip()
        data = self.entrada_data.get().strip()

        # Verifica se todos os campos foram preenchidos
        if not nome or not tipo or not preco or not quantidade or not data:
            messagebox.showwarning("Atenção", "Preencha todos os campos!")
            return

        try:
            preco = float(preco)
            quantidade = int(quantidade)
        except ValueError:
            messagebox.showerror("Erro", "Preço deve ser número decimal e quantidade deve ser número inteiro.")
            return

        # Cria objeto Flor
        venda = Venda(nome, tipo, preco, quantidade,data)

        # Salva a flor no arquivo
        resultado = mae.salvar_vendas([venda])

        # Mostra mensagem de sucesso ou erro
        ut.exibir_mensagem(resultado, "Venda cadastrada com sucesso!", "Erro ao cadastrar venda.")

        # Limpa campos se salvou com sucesso
        if resultado:
            self.limpar_campos()

