
from flask import Flask, request, jsonify
from flask_cors import CORS
from nucleo import NucleoCentral

app = Flask(__name__)

CORS(app, resources={
    r"/*": {
        "origins": [
            "https://sivonaldoemanoelo157-a11y.github.io"
        ]
    }
})

nucleo = NucleoCentral()
historico = []


@app.route("/", methods=["GET"])
def inicio():
    return jsonify({
        "status": "online",
        "projeto": "CyberGuard IA"
    })


@app.route("/analisar", methods=["POST"])
def analisar():
    dados = request.get_json(silent=True) or {}
    mensagem = dados.get("mensagem", "")

    if not isinstance(mensagem, str) or not mensagem.strip():
        return jsonify({
            "erro": "Envie uma mensagem valida para analisar."
        }), 400

    resposta = nucleo.executar(
        "analisar_mensagem",
        {"mensagem": mensagem}
    )

    if not resposta["sucesso"]:
        return jsonify({
            "erro": resposta["erro"]
        }), 400

    resultado = resposta["resultado"]

    registro = {
        "mensagem": mensagem,
        "risco": resultado["risco"]
    }

    historico.insert(0, registro)

    return jsonify({
        "risco": resultado["risco"],
        "resultado": resultado["resultado"],
        "categorias": resultado["categorias"],
        "historico": historico[:20]
    })


@app.route("/historico", methods=["GET"])
def consultar_historico():
    return jsonify(historico[:20])


@app.route("/historico", methods=["DELETE"])
def limpar_historico():
    historico.clear()

    return jsonify({
        "mensagem": "Historico apagado com sucesso."
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
