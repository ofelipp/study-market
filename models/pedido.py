from uuid import uuid4
from enum import Enum
from pydantic import BaseModel, computed_field
from typing import List, Optional

from models.produto import Produto

class SituacaoPedido(Enum):
    ABERTO = 1
    FINALIZADO = 2
    CANCELADO = 3

class Item(BaseModel):
    produto: Produto
    quantidade: int

class Pedido(BaseModel):
    id: Optional[str] = uuid4() # Deveria ser criado depois de avaliar quantos pedidos o cliente tem
    cliente: str
    situacao: SituacaoPedido = SituacaoPedido.ABERTO
    itens: List[Item]

    @computed_field
    @property
    def quantidade_itens(self)-> int:
        return len(self.itens)
    
    @computed_field
    @property
    def valor_total(self)-> int:
        return sum([item.produto.preco_unidade * item.quantidade for item in self.itens])

    def adiciona_item(self, item: Produto):
        return
    
    def remove_item():
        return