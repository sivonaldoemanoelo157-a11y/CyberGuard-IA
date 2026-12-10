import json
from pathlib import Path


class MemoriaPermanente:
    def __init__(self, arquivo="memoria.json"):
        self.arquivo = Path(arquivo)
        self.dados = self._carregar()

    def _carregar(self):
        if not self.arquivo.exists():
            return {}

        try:
            with self.arquivo.open("r", encoding="utf-8") as arquivo:
                dados = json.load(arquivo)

            if not isinstance(dados, dict):
                raise ValueError("O arquivo de memória está inválido.")

            return dados

        except json.JSONDecodeError as erro:
            raise ValueError(
                "Não foi possível ler a memória."
            ) from erro

    def _salvar(self):
        temporario = self.arquivo.with_suffix(".tmp")

        with temporario.open("w", encoding="utf-8") as arquivo:
            json.dump(
                self.dados,
                arquivo,
                ensure_ascii=False,
                indent=4
            )

        temporario.replace(self.arquivo)

    def guardar(self, chave, valor):
        if not isinstance(chave, str) or not chave.strip():
            raise ValueError("A chave precisa ter um nome.")

        self.dados[chave.strip()] = valor
        self._salvar()

        return True

    def buscar(self, chave):
        return self.dados.get(chave)

    def listar(self):
        return self.dados.copy()

    def esquecer(self, chave):
        if chave not in self.dados:
            return False

        del self.dados[chave]
        self._salvar()

        return True


if __name__ == "__main__":
    memoria = MemoriaPermanente("memoria_teste.json")

    memoria.guardar(
        "teste",
        "Memória funcionando!"
    )

    print(memoria.buscar("teste"))
