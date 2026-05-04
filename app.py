from flask import Flask, request, jsonify
from models.Avicultor import Avicultor
import json
import os

app = Flask(__name__)

# Nome do arquivo que vamos manipular
ARQUIVO_JSON = "avicultores.json"

@app.get("/")
def index():
    return '{"versao":"1.0.1"}', 200

@app.get("/health")
def healthCheck():
    return "{'online':'true'}", 200

@app.get("/avicultores")
def getAvicultores():
    # Se o arquivo não existir, retorna lista vazia
    if not os.path.exists(ARQUIVO_JSON):
        return [], 200

    # Abre e lê o arquivo
    with open(ARQUIVO_JSON, "r") as f:
        dados = json.load(f)
    
    return jsonify(dados), 200

@app.post("/avicultores")
def postAvicultores():
    # Pega os dados que vieram do Thunder Client
    corpo = request.get_json()
    
    # Cria o objeto da classe Avicultor
    novo = Avicultor(
        nome=corpo.get("nome"),
        nascimento=corpo.get("nascimento"),
        cpf=corpo.get("cpf"),
        caf=corpo.get("caf")
    )

    # 1. Carrega o que já existe
    lista = []
    if os.path.exists(ARQUIVO_JSON):
        with open(ARQUIVO_JSON, "r") as f:
            lista = json.load(f)

    # 2. Adiciona o novo (usando o toDict da sua classe)
    lista.append(novo.toDict())

    # 3. Salva de volta no arquivo
    with open(ARQUIVO_JSON, "w") as f:
        json.dump(lista, f, indent=4)

    return {"mensagem": "Cadastro realizado!"}, 201

@app.put("/avicultores/<cpf>")
def putAvicultores(cpf):
    corpo = request.get_json()
    
    if not os.path.exists(ARQUIVO_JSON):
        return {"erro": "Arquivo não encontrado"}, 404

    with open(ARQUIVO_JSON, "r") as f:
        lista = json.load(f)

    # Procura o avicultor pelo CPF para atualizar
    for item in lista:
        if item["cpf"] == cpf:
            item["nome"] = corpo.get("nome")
            item["nascimento"] = corpo.get("nascimento")
            item["caf"] = corpo.get("caf")
            break

    with open(ARQUIVO_JSON, "w") as f:
        json.dump(lista, f, indent=4)

    return {"mensagem": "Dados atualizados com sucesso"}, 200

@app.delete("/avicultores/<cpf>")
def deleteAvicultores(cpf):
    if not os.path.exists(ARQUIVO_JSON):
        return {"erro": "Arquivo vazio"}, 404

    with open(ARQUIVO_JSON, "r") as f:
        lista = json.load(f)

    # List comprehension para filtrar (o que você aprendeu ontem!)
    # Cria uma lista nova SEM o avicultor que tem o CPF enviado
    nova_lista = [a for a in lista if a["cpf"] != cpf]

    with open(ARQUIVO_JSON, "w") as f:
        json.dump(nova_lista, f, indent=4)

    return {"mensagem": "Avicultor removido"}, 200

if __name__ == "__main__":
    app.run(debug=True)