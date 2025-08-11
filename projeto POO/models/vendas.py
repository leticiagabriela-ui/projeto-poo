class Venda:
    def __init__(self, nome, tipo, preco, quantidade, data):
        self.nome = nome
        self.tipo = tipo
        self.preco = float(preco)
        self.quantidade = int(quantidade)
        self.data = data

    def to_dict(self):
        return {
            "nome": self.nome,
            "tipo": self.tipo,
            "preco": self.preco,
            "quantidade": self.quantidade,
            "data": self.data
        }
