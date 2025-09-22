from models.produto import Produto

class Notebook(Produto):
    def __init__(self, modelo, cor, preco, categoria, tempoDeBateria):
        super().__init__(modelo, cor, preco, categoria)
        self.__tempoDeBateria = tempoDeBateria

    def getTempoDeBateria(self):
        return self.__tempoDeBateria

    def setTempoDeBateria(self, valor):
        self.__tempoDeBateria = valor

    def getInformacoes(self):
        return super().getInformacoes() + f", Tempo de Bateria: {self.__tempoDeBateria}h"

    def cadastrar(self):
        return "Notebook cadastrado!"
