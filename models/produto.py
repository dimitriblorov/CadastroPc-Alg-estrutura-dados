from abc import ABC, abstractmethod
from models.categoria import Categoria

class Produto(ABC):
    def __init__(self, modelo, cor, preco, categoria: Categoria):
        self.modelo = modelo
        self.cor = cor
        self.preco = preco
        self.categoria = categoria

    def getInformacoes(self):
        return f"Modelo: {self.modelo}, Cor: {self.cor}, Preço: {self.preco}, Categoria: {self.categoria.nome}"

    @abstractmethod
    def cadastrar(self):
        pass
