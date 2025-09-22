from models.produto import Produto

class Desktop(Produto):
    def __init__(self, modelo, cor, preco, categoria, potenciaDaFonte):
        super().__init__(modelo, cor, preco, categoria)
        self._potenciaDaFonte = potenciaDaFonte

    def getPotenciaDaFonte(self):
        return self._potenciaDaFonte

    def setPotenciaDaFonte(self, valor):
        self._potenciaDaFonte = valor

    def getInformacoes(self):
        return super().getInformacoes() + f", Potência da Fonte: {self._potenciaDaFonte}"

    def cadastrar(self):
        return "Desktop cadastrado!"
