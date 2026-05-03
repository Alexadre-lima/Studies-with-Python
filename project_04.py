# Agregação (Ligação  média)

class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

class CarrinhoDecomprar:
    def __init__(self):
        self.produtos = []

    def inserir_produtos(self, produtos):
        self.produtos.append(produtos)

    def listas_produtos(self):
        for Produto in self.produtos:
            print(f"Produto: {Produto.nome} - {Produto.preco}")

curso_python = Produto("Curso de Python", 247)
curso_logica = Produto("Curso de Lógica de programação", 97)

meu_carrinho = CarrinhoDecomprar()

meu_carrinho.inserir_produtos(curso_python)
meu_carrinho.inserir_produtos(curso_logica)

meu_carrinho.listas_produtos()
