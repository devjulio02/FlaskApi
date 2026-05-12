import sqlite3
from flask import Flask, request, jsonify
from marshmallow import ValidationError

from helpers.application import app
from helpers.database import get_conn

from models.Avicultor import Avicultor, AvicultorSchema
from models.Avicula import Avicula, AviculaSchema
from models.Galpao import Galpao, GalpaoSchema
from models.Aviario import Aviario , AviarioSchema

@app.get("/")
def index():
    return '{"versao":"1.0.1"}', 200


@app.get("/health")
def healthCheck():
    return "{'online':'true'}", 200

# ---FUNÇÕES AUXILIARES ----
"""def buscar_avicultor_por_id(id: int):
    try:
        conn = get_conn()
        cursor = conn.cursor()
        stmt = "select * from tb_avicultor where id=?"
        cursor.execute(stmt, (id, ))
        row = cursor.fetchone()
        
        if row is not None:
            return Avicultor(row[0], row[1], row[2], row[3], row[4])
    except sqlite3.Error as e:
        print(f"Erro ao buscar avicultor: {e}")
    return None"""

def buscar_por_id(nome_tabela: str, classe_modelo, id: int):
    try:
        conn = get_conn()
        cursor = conn.cursor()
        
        # Monta a query dinamicamente de forma segura para o nome da tabela
        stmt = f"select * from {nome_tabela} where id=?"
        cursor.execute(stmt, (id, ))
        row = cursor.fetchone()
        
        if row is not None:
            # O '*' desempacota a tupla do banco direto nos parâmetros do __init__ da classe
            return classe_modelo(*row)
            
    except sqlite3.Error as e:
        print(f"Erro ao buscar na tabela {nome_tabela}: {e}")
    return None


# --- ENDPOINTS AVICULTORES ---

@app.get("/avicultores")
def getAvicultores():
    avicultores = []
    conn = None

    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("select * from tb_avicultor") 
    rows = cursor.fetchall()

    for row in rows:
        id = row[0]
        nome = row[1]
        nascimento = row[2]
        cpf = row[3]
        caf = row[4]
        avicultor = Avicultor(id, nome, nascimento, cpf, caf)
        avicultores.append(avicultor.toDict())

    if conn:
        conn.close()

    return jsonify(avicultores), 200

@app.get("/avicultores/<int:id>")
def getByIdAvicultores(id: int):
    # Usa a função auxiliar para buscar no banco
    avicultor = buscar_por_id("tb_avicultor", Avicultor, id)
    
    # Se não encontrar, lança a mensagem amigável com 404
    if avicultor is None:
        return {"mensagem": "O avicultor não foi encontrado"}, 404

    return avicultor.toDict(), 200


@app.post("/avicultores")
def postAvicultores():
    try:
        avicultorJson = request.get_json()
        schema = AvicultorSchema()
        dados_validados = schema.load(avicultorJson)
    except ValidationError as err:
        return jsonify(err.messages), 400

    conn = None
    conn = get_conn()
    cursor = conn.cursor()
    
    # IMPORTANTE: Forçando str() no nascimento como seu professor fez
    cursor.execute(
        "INSERT INTO tb_avicultor(nome, nascimento, cpf, caf) VALUES(?, ?, ?, ?)", 
        (dados_validados["nome"], str(dados_validados["nascimento"]), dados_validados["cpf"], dados_validados["caf"]))

    conn.commit()
    
    if conn:
        conn.close()

    return jsonify({"mensagem": "Avicultor criado com sucesso!"}), 201


@app.put("/avicultores/<int:id>")
def putAvicultores(id):
    try:
        avicultorJson = request.get_json()
        schema = AvicultorSchema()
        dados_validados = schema.load(avicultorJson)
    except ValidationError as err:
        return jsonify(err.messages), 400

    conn = None
    conn = get_conn()
    cursor = conn.cursor()

    # Executa o UPDATE usando o ID que veio na URL da rota
    cursor.execute(
        """
        UPDATE tb_avicultor 
        SET nome = ?, nascimento = ?, cpf = ?, caf = ? 
        WHERE id = ?
        """,
        (dados_validados["nome"], str(dados_validados["nascimento"]), dados_validados["cpf"], dados_validados["caf"], id)
    )
    conn.commit()

    # Verifica se o ID realmente existia e foi alterado
    linhas_alteradas = cursor.rowcount

    if conn:
        conn.close()

    if linhas_alteradas == 0:
        return jsonify({"erro": "Avicultor não encontrado."}), 404

    return jsonify({"mensagem": "Avicultor atualizado com sucesso!"}), 200


@app.delete("/avicultores/<int:id>")
def deleteAvicultores(id: int):
    # 1. Verifica se o avicultor existe antes de tentar deletar
    avicultor = buscar_por_id("tb_avicultor", Avicultor, id)
    
    # Se não existir, lança a mensagem amigável solicitada pelo professor
    if avicultor is None:
        return {"mensagem": "Não foi possível remover: O avicultor informado não existe no sistema."}, 404
    
    # 2. Se existia, prossegue com a remoção de forma segura
    try:
        conn = get_conn()
        cursor = conn.cursor()
        stmt = "delete from tb_avicultor where id=?"
        cursor.execute(stmt, (id, ))
        conn.commit()
    except sqlite3.Error as e:
        print(e)
        return {"mensagem": "Erro interno ao tentar remover o avicultor."}, 500

    return {"mensagem": "Avicultor removido com sucesso!"}, 202

# --- ENDPOINTS AVICULAS ---
@app.get("/aviculas")
def getAviculas():
    aviculas = []
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("select id, endereco, territorio from tb_avicula") 
    rows = cursor.fetchall()

    for row in rows:
        avicula = Avicula(row[0], row[1], row[2])
        aviculas.append(avicula.toDict())

    if conn:
        conn.close()
    return jsonify(aviculas), 200

@app.get("/aviculas/<int:id>")
def getByIdAviculas(id: int):
    # Usa a função auxiliar para buscar no banco
    aviculas = buscar_por_id("tb_avicula", Avicula, id)
    
    # Se não encontrar, lança a mensagem amigável com 404
    if aviculas is None:
        return {"mensagem": "A avicula não foi encontrada"}, 404

    return aviculas.toDict(), 200


@app.post("/aviculas")
def postAviculas():
    try:
        aviculaJson = request.get_json()
        schema = AviculaSchema()
        dados_validados = schema.load(aviculaJson)
    except ValidationError as err:
        return jsonify(err.messages), 400

    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO tb_avicula(endereco, territorio) VALUES(?, ?)", 
        (dados_validados["endereco"], dados_validados["territorio"])
    )
    conn.commit()
    
    if conn:
        conn.close()
    return jsonify({"mensagem": "Ávicula criada com sucesso!"}), 201


@app.put("/aviculas/<int:id>")
def putAviculas(id):
    try:
        aviculaJson = request.get_json()
        schema = AviculaSchema()
        dados_validados = schema.load(aviculaJson)
    except ValidationError as err:
        return jsonify(err.messages), 400

    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE tb_avicula SET endereco = ?, territorio = ? WHERE id = ?",
        (dados_validados["endereco"], dados_validados["territorio"], id)
    )
    conn.commit()
    linhas_alteradas = cursor.rowcount

    if conn:
        conn.close()

    if linhas_alteradas == 0:
        return jsonify({"erro": "Ávicula não encontrada."}), 404
    return jsonify({"mensagem": "Ávicula atualizada com sucesso!"}), 200


@app.delete("/aviculas/<int:id>")
def deleteAvicula(id: int):
    # 1. Verifica se o avicultor existe antes de tentar deletar
    aviculas = buscar_por_id("tb_avicula", Avicula, id)
    
    # Se não existir, lança a mensagem amigável solicitada pelo professor
    if aviculas is None:
        return {"mensagem": "Não foi possível remover: A avicula informada não existe no sistema."}, 404
    
    # 2. Se existia, prossegue com a remoção de forma segura
    try:
        conn = get_conn()
        cursor = conn.cursor()
        stmt = "delete from tb_avicula where id=?"
        cursor.execute(stmt, (id, ))
        conn.commit()
    except sqlite3.Error as e:
        print(e)
        return {"mensagem": "Erro interno ao tentar remover o avicultor."}, 500

    return {"mensagem": "Avicula removida com sucesso!"}, 202

# --- ENDPOINTS PARA GALPOES---
@app.get("/galpoes")
def getGalpoes():
    galpoes = []
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("select id, nome, capacidade, tipo from tb_galpao") 
    rows = cursor.fetchall()

    for row in rows:
        galpao = Galpao(row[0], row[1], row[2], row[3])
        galpoes.append(galpao.toDict())

    if conn:
        conn.close()
    return jsonify(galpoes), 200

@app.get("/galpoes/<int:id>")
def getByIdGalpoes(id: int):
    # Usa a função auxiliar para buscar no banco
    galpoes = buscar_por_id("tb_galpao", Galpao, id)
    
    # Se não encontrar, lança a mensagem amigável com 404
    if galpoes is None:
        return {"mensagem": "O galpão não foi encontrado"}, 404

    return galpoes.toDict(), 200

@app.post("/galpoes")
def postGalpoes():
    try:
        galpaoJson = request.get_json()
        schema = GalpaoSchema()
        dados_validados = schema.load(galpaoJson)
    except ValidationError as err:
        return jsonify(err.messages), 400

    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO tb_galpao(nome, capacidade, tipo) VALUES(?, ?, ?)", 
        (dados_validados["nome"], dados_validados["capacidade"], dados_validados["tipo"])
    )
    conn.commit()
    
    if conn:
        conn.close()
    return jsonify({"mensagem": "Galpão criado com sucesso!"}), 201


@app.delete("/galpoes/<int:id>")
def deleteGalpoes(id: int):
    # 1. Verifica se o avicultor existe antes de tentar deletar
    galpoes = buscar_por_id("tb_Galpao", Galpao, id)
    
    # Se não existir, lança a mensagem amigável solicitada pelo professor
    if galpoes is None:
        return {"mensagem": "Não foi possível remover: O galpão informado não existe no sistema."}, 404
    
    # 2. Se existia, prossegue com a remoção de forma segura
    try:
        conn = get_conn()
        cursor = conn.cursor()
        stmt = "delete from tb_galpao where id=?"
        cursor.execute(stmt, (id, ))
        conn.commit()
    except sqlite3.Error as e:
        print(e)
        return {"mensagem": "Erro interno ao tentar remover o galpão."}, 500

    return {"mensagem": "Galpão removido com sucesso!"}, 202

# --- ENDPOINTS PARA AVIARIOS---
@app.get("/aviarios")
def getAviarios():
    aviarios = []
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("select id, nome, capacidade from tb_aviario") 
    rows = cursor.fetchall()

    for row in rows:
        aviario = Aviario(row[0], row[1], row[2])
        aviarios.append(aviario.toDict())

    if conn:
        conn.close()
    return jsonify(aviarios), 200

@app.get("/aviarios/<int:id>")
def getByIdAviarios(id: int):
    # Usa a função auxiliar para buscar no banco
    aviarios = buscar_por_id("tb_aviario", Aviario, id)
    
    # Se não encontrar, lança a mensagem amigável com 404
    if aviarios is None:
        return {"mensagem": "O Aviário não foi encontrado"}, 404

    return aviarios.toDict(), 200

@app.post("/aviarios")
def postAviarios():
    try:
        aviarioJson = request.get_json()
        schema = AviarioSchema()
        dados_validados = schema.load(aviarioJson)
    except ValidationError as err:
        return jsonify(err.messages), 400

    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO tb_aviario(nome, capacidade) VALUES(?, ?)", 
        (dados_validados["nome"], dados_validados["capacidade"])
    )
    conn.commit()
    
    if conn:
        conn.close()
    return jsonify({"mensagem": "Aviário criado com sucesso!"}), 201


@app.put("/aviarios/<int:id>")
def putAviarios(id):
    try:
        aviarioJson = request.get_json()
        schema = AviarioSchema()
        dados_validados = schema.load(aviarioJson)
    except ValidationError as err:
        return jsonify(err.messages), 400

    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE tb_aviario SET nome = ?, capacidade = ? WHERE id = ?",
        (dados_validados["nome"], dados_validados["capacidade"], id)
    )
    conn.commit()
    linhas_alteradas = cursor.rowcount

    if conn:
        conn.close()

    if linhas_alteradas == 0:
        return jsonify({"erro": "Aviário não encontrado."}), 404
    return jsonify({"mensagem": "Aviário atualizado com sucesso!"}), 200


@app.delete("/aviarios/<int:id>")
def deleteAviarios(id: int):
    # 1. Verifica se o avicultor existe antes de tentar deletar
    aviarios = buscar_por_id("tb_aviario", Aviario, id)
    
    # Se não existir, lança a mensagem amigável solicitada pelo professor
    if aviarios is None:
        return {"mensagem": "Não foi possível remover: O aviário informado não existe no sistema."}, 404
    
    # 2. Se existia, prossegue com a remoção de forma segura
    try:
        conn = get_conn()
        cursor = conn.cursor()
        stmt = "delete from tb_aviario where id=?"
        cursor.execute(stmt, (id, ))
        conn.commit()
    except sqlite3.Error as e:
        print(e)
        return {"mensagem": "Erro interno ao tentar remover o aviario."}, 500

    return {"mensagem": "Aviário removido com sucesso!"}, 202

# /avicultores - nome, cpf, caf, nascimento
# /avicolas
# /aviarios ou /galpoes
