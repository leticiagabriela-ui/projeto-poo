import tkinter as tk
from Janelas.flor.janela_cadastrar_flor import JanelaCadastroFlor
from Janelas.flor.janela_atualizar_flor import janelaatualizarflor
from Janelas.flor.janela_buscar_flor import Janelabuscarflor
from Janelas.funcionario.janela_cadastrar_funcionario import JanelaCadastrofuncionario
from Janelas.funcionario.janela_buscar_funcionario import JanelaBuscafuncionario
from Janelas.cliente.janela_cadastrar_cliente import Janelacadastrarcliente
from Janelas.vendas.janela_cadastrar_venda import Janelacadastrovenda
from Janelas.vendas.janela_buscar_venda import Janelabuscarvenda

class janelaprincipal:

    def __init__(self): 
        self.janela = tk.Tk()
        self.janela.title("Sistema de uma floricultura")
        self.janela.geometry("400x300")
        
        self.menu_bar = tk.Menu(self.janela)
        self.janela.config(menu=self.menu_bar)

        menu_flores = tk.Menu(self.menu_bar, tearoff=0)
        self.menu_bar.add_cascade(label="flores", menu=menu_flores)
        menu_flores.add_command(label="Cadastrar flor", command=self.abrir_janela_cadastro_flor)
        menu_flores.add_command(label="Buscar flor", command=self.abrir_janela_busca_flor)

        menu_flores.add_separator()
        menu_flores.add_command(label="Sair", command=self.janela.quit)

        menu_funcionario = tk.Menu(self.menu_bar, tearoff=0)
        self.menu_bar.add_cascade(label="funcionario", menu=menu_funcionario)
        menu_funcionario.add_command(label="cadastrar funcionarios", command=self.abrir_janela_cadastrar_funcionario)
        menu_funcionario.add_command(label="Atualizar funcionarios", command=self.abrir_janela_buscar_funcionario)
        
        menu_cliente = tk.Menu(self.menu_bar, tearoff=0)
        self.menu_bar.add_cascade(label="cliente", menu=menu_cliente)
        menu_cliente.add_command(label="Cadastrar cliente", command=self.abrir_janela_cadastro_cliente)

        menu_venda = tk.Menu(self.menu_bar, tearoff=0)
        self.menu_bar.add_cascade(label="venda", menu=menu_venda)
        menu_venda.add_command(label="Cadastrar venda", command=self.abrir_Janela_cadastro_venda)
        menu_venda.add_command(label="buscar venda ", command= self.abrir_janela_buscar_venda)

        self.janela.mainloop()

    def centralizar_janela(self):
        largura = 400
        altura = 300
        largura_tela = self.janela.winfo_screenwidth()
        altura_tela = self.janela.winfo_screenheight()
        x = (largura_tela // 2) - (largura // 2)
        y = (altura_tela // 2) - (altura // 2)
        self.janela.geometry(f"{largura}x{altura}+{x}+{y}")

    def limpar_widgets(self):
        if len(self.janela.winfo_children()) > 1:
            self.janela.winfo_children()[1].destroy()

    def abrir_janela_cadastro_flor(self):
        self.limpar_widgets()
        JanelaCadastroFlor(self.janela)

    def abrir_janela_busca_flor(self):
       self.limpar_widgets()
       Janelabuscarflor(self.janela)

    def abrir_janela_atualizar_flor(self):
       self.limpar_widgets()
       janelaatualizarflor(self.janela)
        
    def abrir_janela_cadastrar_funcionario(self):
        self.limpar_widgets()
        JanelaCadastrofuncionario (self.janela)
    
    def abrir_janela_buscar_funcionario(self):
       self.limpar_widgets()
       JanelaBuscafuncionario(self.janela)

    def abrir_janela_cadastro_cliente(self):
        self.limpar_widgets()
        Janelacadastrarcliente(self.janela)
    
    def abrir_Janela_cadastro_venda(self):
        self.limpar_widgets()
        Janelacadastrovenda(self.janela)

    def abrir_janela_buscar_venda(self):
        self.limpar_widgets()
        Janelabuscarvenda(self.janela)


janelaprincipal()