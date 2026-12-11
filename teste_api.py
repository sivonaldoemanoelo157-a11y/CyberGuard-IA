import unittest

from app import app, historico


class TesteAPI(unittest.TestCase):

    def setUp(self):
        self.cliente = app.test_client()
        historico.clear()

    def test_rota_inicial(self):
        resposta = self.cliente.get("/")
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(resposta.json["status"], "online")

    def test_analisar_mensagem_suspeita(self):
        resposta = self.cliente.post(
            "/analisar",
            json={"mensagem": "Sua conta foi bloqueada. Ação imediata!"}
        )

        self.assertEqual(resposta.status_code, 200)
        self.assertIn("risco", resposta.json)
        self.assertIn("categorias", resposta.json)

    def test_mensagem_vazia(self):
        resposta = self.cliente.post(
            "/analisar",
            json={"mensagem": ""}
        )

        self.assertEqual(resposta.status_code, 400)

    def test_consultar_historico(self):
        self.cliente.post(
            "/analisar",
            json={"mensagem": "Mensagem de teste"}
        )

        resposta = self.cliente.get("/historico")

        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(len(resposta.json), 1)

    def test_limpar_historico(self):
        self.cliente.post(
            "/analisar",
            json={"mensagem": "Mensagem de teste"}
        )

        resposta = self.cliente.delete("/historico")

        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(self.cliente.get("/historico").json, [])


if __name__ == "__main__":
    unittest.main()
