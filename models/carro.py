from models.base import BaseModel

class Carro(BaseModel):

    arquivo = "carros.json"

    def __init__(self, marca, modelo, ano):
        self.__marca = marca
        self.__modelo = modelo
        self.__ano = ano

    def get_marca(self): return self.__marca
    def get_modelo(self): return self.__modelo
    def get_ano(self): return self.__ano
    
    def set_marca(self, marca): self.__marca = marca
    def set_modelo(self, modelo): self.__modelo = modelo
    def set_ano(self, ano): self.__ano = ano
    
    def salvar_carro(self):
        dados = {
            "marca": self.get_marca(),
            "modelo": self.get_modelo(),
            "ano": self.get_ano()
        }
        super().salvar(dados)
