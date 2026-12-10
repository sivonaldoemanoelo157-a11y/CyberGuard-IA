class NucleoCentral:
    def __init__(self):
        self.modulos = {}
        self.ativo = True

    def registrar_modulo(self, nome, funcao):
        if not callable(funcao):
            raise TypeError("O módulo precisa ser uma função.")

        self.modulos[nome] = funcao

    def executar(self, nome, dados=None):
        if not self.ativo:
            return {
                "sucesso": False,
                "erro": "Núcleo desativado."
            }

        if nome not in self.modulos:
            return {
                "sucesso": False,
                "erro": "Módulo não encontrado."
            }

        try:
            resultado = self.modulos[nome](dados or {})
            return {
                "sucesso": True,
                "modulo": nome,
                "resultado": resultado
            }

        except Exception as erro:
            return {
                "sucesso": False,
                "modulo": nome,
                "erro": str(erro)
            }


def modulo_teste(dados):
    return {
        "mensagem": "Núcleo central funcionando!",
        "dados_recebidos": dados
    }


if __name__ == "__main__":
    cerebro = NucleoCentral()
    cerebro.registrar_modulo("teste", modulo_teste)

    print(cerebro.executar(
        "teste",
        {"comando": "primeiro teste"}
    ))
