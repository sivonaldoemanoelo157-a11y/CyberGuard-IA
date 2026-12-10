
from memoria import MemoriaPermanente
from app import verificar_mensagem


class NucleoCentral:
    def __init__(self, arquivo_memoria="memoria.json"):
        self.modulos = {}
        self.ativo = True
        self.memoria = MemoriaPermanente(arquivo_memoria)

        self.registrar_modulo("guardar", self._guardar)
        self.registrar_modulo("buscar", self._buscar)
        self.registrar_modulo("listar", self._listar)
        self.registrar_modulo("esquecer", self._esquecer)
        self.registrar_modulo(
            "analisar_mensagem",
            self._analisar_mensagem
        )

    def registrar_modulo(self, nome, funcao):
        if not isinstance(nome, str) or not nome.strip():
            raise ValueError("O nome do módulo precisa ser informado.")

        if not callable(funcao):
            raise TypeError("O módulo precisa ser uma função.")

        self.modulos[nome.strip()] = funcao

    def executar(self, nome, dados=None):
        if not self.ativo:
            return {"sucesso": False, "erro": "Núcleo desativado."}

        if nome not in self.modulos:
            return {"sucesso": False, "erro": "Módulo não encontrado."}

        if dados is None:
            dados = {}

        if not isinstance(dados, dict):
            return {
                "sucesso": False,
                "modulo": nome,
                "erro": "Os dados precisam ser enviados em formato de dicionário."
            }

        try:
            resultado = self.modulos[nome](dados)

            return {
                "sucesso": True,
                "modulo": nome,
                "resultado": resultado
            }

        except (KeyError, TypeError, ValueError, OSError) as erro:
            return {
                "sucesso": False,
                "modulo": nome,
                "erro": str(erro)
            }

        except Exception as erro:
            return {
                "sucesso": False,
                "modulo": nome,
                "erro": f"Erro inesperado: {erro}"
            }

    def _analisar_mensagem(self, dados):
        mensagem = dados.get("mensagem")

        if not isinstance(mensagem, str) or not mensagem.strip():
            raise ValueError("Informe uma mensagem válida.")

        risco, resultado, encontrados = verificar_mensagem(mensagem)

        return {
            "risco": risco,
            "resultado": resultado,
            "categorias": encontrados
        }

    def _guardar(self, dados):
        if "chave" not in dados or "valor" not in dados:
            raise ValueError("Informe 'chave' e 'valor' para guardar.")

        chave = dados["chave"]
        valor = dados["valor"]

        self.memoria.guardar(chave, valor)

        return {
            "mensagem": "Informação guardada com sucesso!",
            "chave": chave
        }

    def _buscar(self, dados):
        if "chave" not in dados:
            raise ValueError("Informe a 'chave' que deseja buscar.")

        chave = dados["chave"]

        return {
            "chave": chave,
            "valor": self.memoria.buscar(chave)
        }

    def _listar(self, dados):
        return self.memoria.listar()

    def _esquecer(self, dados):
        if "chave" not in dados:
            raise ValueError("Informe a 'chave' que deseja esquecer.")

        chave = dados["chave"]
        apagado = self.memoria.esquecer(chave)

        return {
            "apagado": apagado,
            "chave": chave
        }


if __name__ == "__main__":
    cerebro = NucleoCentral("memoria_teste.json")

    print("TESTE 1 - GUARDAR")
    print(cerebro.executar(
        "guardar",
        {"chave": "teste", "valor": "Cérebro conectado à memória!"}
    ))

    print("\nTESTE 2 - BUSCAR")
    print(cerebro.executar("buscar", {"chave": "teste"}))

    print("\nTESTE 3 - LISTAR")
    print(cerebro.executar("listar"))

    print("\nTESTE 4 - ESQUECER")
    print(cerebro.executar("esquecer", {"chave": "teste"}))

    print("\nTESTE 5 - ANALISAR MENSAGEM")
    print(cerebro.executar(
        "analisar_mensagem",
        {"mensagem": "Sua conta foi bloqueada. Ação imediata!"}
    ))
