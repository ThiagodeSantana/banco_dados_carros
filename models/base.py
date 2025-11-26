import json
import os

class BaseModel:
   

    arquivo = ""  # cada classe filha define seu próprio arquivo

    def salvar(self, dados):

        # 1 - Lê todos os dados antigos
        lista = self.carregar_dados()

        # 2 - Adiciona os dados novos
        lista.append(dados)

        # 3 - Reescreve o arquivo com a lista atualizada
        with open(self.arquivo, "w", encoding="utf-8") as f:
            json.dump(lista, f, indent=4, ensure_ascii=False)

    def carregar_dados(self):

        # Se o arquivo ainda não existe, começamos com lista vazia
        if not os.path.exists(self.arquivo):
            return []

        # Caso exista, carregamos tudo
        with open(self.arquivo, "r", encoding="utf-8") as f:
            return json.load(f)

