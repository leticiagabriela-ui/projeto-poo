import tkinter as tk
from tkinter import messagebox
from manipulacaodearquivos.flor import Flor
import manipulacaodearquivos.flor as mae
import utils as ut
from models.flor import Flor

class JanelaCadastroFlor:
    def __init__(self, janela):
        self.frame = tk.Frame(janela)
        self.frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        # Nome
        tk.Label(self.frame, text="Nome da Flor:").grid(row=0, column=0, sticky='E', padx=5, pady=5)
        self.entrada_nome = tk.Entry(self.frame)
        self.entrada_nome.grid(row=0, column=1, sticky='W', padx=5, pady=5)

        # Tipo
        tk.Label(self.frame, text="Tipo:").grid(row=1, column=0, sticky='E', padx=5, pady=5)
        self.entrada_tipo = tk.Entry(self.frame)
        self.entrada_tipo.grid(row=1, column=1, sticky='W', padx=5, pady=5)

        # Preço
        tk.Label(self.frame, text="Preço:").grid(row=2, column=0, sticky='E', padx=5, pady=5)
        self.entrada_preco = tk.Entry(self.frame)
        self.entrada_preco.grid(row=2, column=1, sticky='W', padx=5, pady=5)

        # Quantidade
        tk.Label(self.frame, text="Quantidade:").grid(row=3, column=0, sticky='E', padx=5, pady=5)
        self.entrada_quantidade = tk.Entry(self.frame)
        self.entrada_quantidade.grid(row=3, column=1, sticky='W', padx=5, pady=5)

        # Botão Salvar
        botao = tk.Button(self.frame, text="Salvar", command=self.cadastrar_flor)
        botao.grid(row=4, column=0, padx=5, pady=10, columnspan=2)

    def limpar_campos(self):
        self.entrada_nome.delete(0, 'end')
        self.entrada_tipo.delete(0, 'end')
        self.entrada_preco.delete(0, 'end')
        self.entrada_quantidade.delete(0, 'end')
        self.entrada_nome.focus()

    def cadastrar_flor(self):
        nome = self.entrada_nome.get().strip()
        tipo = self.entrada_tipo.get().strip()
        preco = self.entrada_preco.get().strip()
        quantidade = self.entrada_quantidade.get().strip()

        # Verifica se todos os campos foram preenchidos
        if not nome or not tipo or not preco or not quantidade:
            messagebox.showwarning("Atenção", "Preencha todos os campos!")
            return

        try:
            preco = float(preco)
            quantidade = int(quantidade)
        except ValueError:
            messagebox.showerror("Erro", "Preço deve ser número decimal e quantidade deve ser número inteiro.")
            return

        # Cria objeto Flor
        flor = Flor(nome, tipo, preco, quantidade)

        # Salva a flor no arquivo
        resultado = mae.salvar_flores([flor])

        # Mostra mensagem de sucesso ou erro
        ut.exibir_mensagem(resultado, "Flor cadastrada com sucesso!", "Erro ao cadastrar flor.")

        # Limpa campos se salvou com sucesso
        if resultado:
            self.limpar_campos()
