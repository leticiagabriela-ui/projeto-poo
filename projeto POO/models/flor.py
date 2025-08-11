class Flor:
    def __init__(self, nome, tipo, preco, quantidade):
        self.nome = nome
        self.tipo = tipo
        self.preco = preco
        self.quantidade = quantidade

    def to_dict(self):
        return {
            'nome': self.nome,
            'tipo': self.tipo,
            'preco': self.preco,
            'quantidade': self.quantidade
        }