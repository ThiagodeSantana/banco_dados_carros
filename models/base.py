import json
import os

class BaseModel:
    arquivo = ""

    def salvar(self, dados):
        lista = self.carregar_dados()
        lista.append(dados)

        with open(self.arquivo, "w", encoding="utf-8") as f:
            json.dump(lista, f, indent=4, ensure_ascii=False)

    def carregar_dados(self):
        if not os.path.exists(self.arquivo):
            return []

        try:
            with open(self.arquivo, "r", encoding="utf-8") as f:
                conteudo = f.read().strip()

                if not conteudo:
                    return []

                return json.loads(conteudo)
        except:
            return []
