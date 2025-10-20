from pydantic import BaseModel


class Produto(BaseModel):
    id: str
    nome: str
    descricao: str
    quantidade_estoque: int
    preco_unidade: float