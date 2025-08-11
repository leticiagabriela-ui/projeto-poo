class pedido:
    def listar_pedidos(self):
        if not self.pedidos:
             print(f"{self.nome} ainda não fez nenhum pedido.")
        else:
            for pedido in self.pedidos:
                print(pedido)

    def cadastrar_pedido(self, flor, quantidade):
        pedido= {
            "flor": flor,
            "quantidade": quantidade,
            "total": flor.preco * quantidade
        }
        self.historico_pedido.append(pedido)
