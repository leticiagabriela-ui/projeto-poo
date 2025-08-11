import tkinter as tk
import manipulacaodearquivos.flor as mal
import manipulacaodearquivos.funcionario as mae
import manipulacaodearquivos.cliente as maa
from Janelas.flor.janela_atualizar_flor import janelaatualizarflor
from tkinter import messagebox
import utils as ut

class Janelabuscarflor:
    def __init__(self, janela):
        self.janela = janela
        self.frame = tk.Frame(janela, width=420, height=350)
        self.frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        label_nome = tk.Label(self.frame, text="Nome: ")
        label_nome.grid(row=0, column=0, sticky='E', padx=5, pady=5)

        self.entrada_nome = tk.Entry(self.frame)
        self.entrada_nome.grid(row=0, column=1, sticky='W', padx=5, pady=5)
        self.entrada_nome.focus()

        self.botao = tk.Button(self.frame, text="Buscar", command=self.buscar_flor)
        self.botao.grid(row=1, column=0, padx=5, pady=5, columnspan=2)

        self.label_nome_resultado = tk.Label(self.frame, text="Nome: ")
        self.label_nome_resultado.grid(row=2, column=0, sticky='W', padx=5, pady=5, columnspan=2)

        self.label_tipo_resultado = tk.Label(self.frame, text="Tipo: ")
        self.label_tipo_resultado.grid(row=3, column=0, sticky='W', padx=5, pady=5, columnspan=2)

        self.label_preco_resultado = tk.Label(self.frame, text="Preço: ")
        self.label_preco_resultado.grid(row=4, column=0, sticky='W', padx=5, pady=5, columnspan=2)

        self.label_quantidade_resultado = tk.Label(self.frame, text="Quantidade: ")
        self.label_quantidade_resultado.grid(row=5, column=0, sticky='W', padx=5, pady=5, columnspan=2)

        self.botao_atualizar = tk.Button(self.frame, text="Atualizar", command=self.atualizar_flor, state='disabled')
        self.botao_atualizar.grid(row=6, column=0, padx=5, pady=5, sticky='E')

        self.botao_remover = tk.Button(self.frame, text="Remover", command=self.remover_flor, state='disabled')
        self.botao_remover.grid(row=6, column=1, padx=5, pady=5, sticky='W')

        self.reset_textos_labels()

    def limpar_campos(self):
        self.entrada_nome.delete(0, 'end')

    def reset_textos_labels(self):
        self.label_nome_resultado.config(text="Nome: ")
        self.label_tipo_resultado.config(text="Tipo: ")
        self.label_preco_resultado.config(text="Preço: ")
        self.label_quantidade_resultado.config(text="Quantidade: ")

    def exibir_resultado(self, resultado):
        self.label_nome_resultado.config(text=f"Nome: {resultado.nome}")
        self.label_tipo_resultado.config(text=f"Tipo: {resultado.tipo}")
        self.label_preco_resultado.config(text=f"Preço: R$ {float(resultado.preco):.2f}")
        self.label_quantidade_resultado.config(text=f"Quantidade: {resultado.quantidade}")

    def buscar_flor(self):
        nome = self.entrada_nome.get()
        resultado = mal.buscar_flor(nome)
        if resultado:
            self.flor_buscada = resultado
            self.exibir_resultado(resultado)
            self.habilitar_botoes()
        else:
            self.flor_buscada = None
            self.reset_textos_labels()
            messagebox.showinfo("Não encontrada!", "Flor não encontrada.")

        self.limpar_campos()

    def habilitar_botoes(self):
        self.botao_atualizar.config(state='normal')
        self.botao_remover.config(state='normal')

    def atualizar_flor(self):
        if self.flor_buscada:
            janelaatualizarflor(self.janela, self.flor_buscada)
            self.frame.destroy()

    def remover_flor(self):
        tem_ctz = messagebox.askyesno("Tem certeza?", "Tem certeza de que deseja remover esta flor?")
        if tem_ctz:
            resultado = mal.remover_flor_por_nome(self.flor_buscada.nome)
            ut.exibir_mensagem(resultado, "Flor removida com sucesso!", "Flor não encontrada.")
            self.frame.destroy()
