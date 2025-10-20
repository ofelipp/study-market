from fastapi import FastAPI


## =============== Mocked ===========================
from models.pedido import Item, Pedido, SituacaoPedido
from models.produto import Produto


lista_produtos_local= [
    Produto(id="1", nome="Produto A", descricao="", quantidade_estoque=10, preco_unidade=15.0),
    Produto(id="2", nome="Produto B", descricao="", quantidade_estoque=5, preco_unidade=23.67),
    Produto(id="3", nome="Produto C", descricao="", quantidade_estoque=2, preco_unidade=100.0)
]

lista_pedidos_cliente_local= [
    Pedido(
        id="ABC1", cliente="ABC", 
        itens=[
            Item(produto=lista_produtos_local[0], quantidade=1),
            Item(produto=lista_produtos_local[2], quantidade=3)
        ]
    ),
    Pedido(
        cliente="ABC", 
        itens=[
            Item(produto=lista_produtos_local[1], quantidade=2)
        ]
    ),
    Pedido(
        id="CBA1", cliente="CBA", 
        itens=[
            Item(produto=lista_produtos_local[1], quantidade=10)
        ]
    )
]

## ==================================================



vendedor = FastAPI()

@vendedor.get("/")
def saudacao():
    return {
        "message": "Ola, Seja muito bem vindo ao mercado 'study-market'! O que deseja comprar hoje?"
    }

@vendedor.get("/produtos")
def lista_produtos():
    return lista_produtos_local

@vendedor.get("/produtos/{id_produto}")
def consulta_produto(id_produto: str):
    return [produto for produto in lista_produtos_local if produto.id == id_produto]

@vendedor.post("/pedidos/{id_cliente}")
def cria_pedido(id_cliente: str):
    raise NotImplementedError()

@vendedor.get("/pedidos/{id_cliente}")
def lista_pedidos(id_cliente: str):
    return [pedido for pedido in lista_pedidos_cliente_local if pedido.cliente == id_cliente]

@vendedor.get("/pedidos/{id_cliente}/{id_pedido}")
def consulta_pedido(id_cliente: str, id_pedido: str):
    return [
        pedido for pedido in lista_pedidos_cliente_local 
        if pedido.cliente == id_cliente and pedido.id == id_pedido
    ]

@vendedor.put("/pedidos/{id_cliente}/{id_pedido}")
def atualiza_pedido(id_cliente: str, id_pedido: str):
    raise NotImplementedError()

if __name__ == "__main__":
    print("Principal")
    