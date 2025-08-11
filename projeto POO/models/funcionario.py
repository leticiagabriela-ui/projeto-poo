class Funcionario:
    def __init__(self, nome, cpf, funcao):
        self.nome = nome
        self.cpf = cpf
        self.funcao = funcao

    def to_dict(self):
        return {
            'nome': self.nome,
            'cpf': self.cpf,
            'funcao': self.funcao
        }
