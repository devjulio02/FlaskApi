import sqlite3
from flask import Flask, request, jsonify, current_app
from marshmallow import ValidationError

from helpers.application import app
from helpers.database import get_conn
from helpers.logger import logger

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
        logger.info("Abrindo a conexão com o banco")
        conn = get_conn()
        cursor = conn.cursor()
        
        logger.info("Preparando statement.")
        stmt = f"select * from {nome_tabela} where id=?"
        cursor.execute(stmt, (id, ))
        
        row = cursor.fetchone()
        logger.info("Lendo informações do resultado da consulta ao banco")
        
        if row is not None:
            return classe_modelo(*row)
            
    except sqlite3.Error as e:
        logger.error(f"Erro ao buscar na tabela {nome_tabela}: {e}")
    return None


# --- ENDPOINTS AVICULTORES ---

@app.get("/avicultores")
def getAvicultores():
    logger.info("Listando todos os avicultores")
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
    logger.info(f"Listando avicultores pelo id: {id}")
    avicultor = buscar_por_id("tb_avicultor", Avicultor, id)
    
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
    
    cursor.execute(
        "INSERT INTO tb_avicultor(nome, nascimento, cpf, caf) VALUES(?, ?, ?, ?)", 
        (dados_validados["nome"], str(dados_validados["nascimento"]), dados_validados["cpf"], dados_validados["caf"]))

    conn.commit()
    
    if conn:
        conn.close()

    logger.info("Avicultor criado com sucesso.")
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

    cursor.execute(
        """
        UPDATE tb_avicultor 
        SET nome = ?, nascimento = ?, cpf = ?, caf = ? 
        WHERE id = ?
        """,
        (dados_validados["nome"], str(dados_validados["nascimento"]), dados_validados["cpf"], dados_validados["caf"], id)
    )
    conn.commit()

    linhas_alteradas = cursor.rowcount

    if conn:
        conn.close()

    if linhas_alteradas == 0:
        return jsonify({"erro": "Avicultor não encontrado."}), 404

    logger.info(f"Avicultor id {id} atualizado com sucesso.")
    return jsonify({"mensagem": "Avicultor atualizado com sucesso!"}), 200


@app.delete("/avicultores/<int:id>")
def deleteAvicultores(id: int):
    logger.info(f"Tentativa de deleção do avicultor id: {id}")
    avicultor = buscar_por_id("tb_avicultor", Avicultor, id)
    
    if avicultor is None:
        return {"mensagem": "Não foi possível remover: O avicultor informado não existe no sistema."}, 404
    
    try:
        conn = get_conn()
        cursor = conn.cursor()
        stmt = "delete from tb_avicultor where id=?"
        cursor.execute(stmt, (id, ))
        conn.commit()
    except sqlite3.Error as e:
        logger.error(f"Erro ao deletar avicultor: {e}")
        return {"mensagem": "Erro interno ao tentar remover o avicultor."}, 500

    logger.info(f"Avicultor id {id} removido com sucesso.")
    return {"mensagem": "Avicultor removido com sucesso!"}, 202

# --- ENDPOINTS AVICULAS ---
@app.get("/aviculas")
def getAviculas():
    logger.info("Listando todas as áviculas")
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
    logger.info(f"Listando ávicula pelo id: {id}")
    aviculas = buscar_por_id("tb_avicula", Avicula, id)
    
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
        
    logger.info("Ávicula criada com sucesso.")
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
        
    logger.info(f"Ávicula id {id} atualizada com sucesso.")
    return jsonify({"mensagem": "Ávicula atualizada com sucesso!"}), 200


@app.delete("/aviculas/<int:id>")
def deleteAvicula(id: int):
    logger.info(f"Tentativa de deleção da ávicula id: {id}")
    aviculas = buscar_por_id("tb_avicula", Avicula, id)
    
    if aviculas is None:
        return {"mensagem": "Não foi possível remover: A avicula informada não existe no sistema."}, 404
    
    try:
        conn = get_conn()
        cursor = conn.cursor()
        stmt = "delete from tb_avicula where id=?"
        cursor.execute(stmt, (id, ))
        conn.commit()
    except sqlite3.Error as e:
        logger.error(f"Erro ao deletar ávicula: {e}")
        return {"mensagem": "Erro interno ao tentar remover a avicula."}, 500

    logger.info(f"Ávicula id {id} removida com sucesso.")
    return {"mensagem": "Avicula removida com sucesso!"}, 202

# --- ENDPOINTS PARA GALPOES---
@app.get("/galpoes")
def getGalpoes():
    logger.info("Listando todos os galpões")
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
    logger.info(f"Listando galpão pelo id: {id}")
    galpoes = buscar_por_id("tb_galpao", Galpao, id)
    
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
        
    logger.info("Galpão criado com sucesso.")
    return jsonify({"mensagem": "Galpão criado com sucesso!"}), 201


@app.delete("/galpoes/<int:id>")
def deleteGalpoes(id: int):
    logger.info(f"Tentativa de deleção do galpão id: {id}")
    galpoes = buscar_por_id("tb_galpao", Galpao, id)
    
    if galpoes is None:
        return {"mensagem": "Não foi possível remover: O galpão informado não existe no sistema."}, 404
    
    try:
        conn = get_conn()
        cursor = conn.cursor()
        stmt = "delete from tb_galpao where id=?"
        cursor.execute(stmt, (id, ))
        conn.commit()
    except sqlite3.Error as e:
        logger.error(f"Erro ao deletar galpão: {e}")
        return {"mensagem": "Erro interno ao tentar remover o galpão."}, 500

    logger.info(f"Galpão id {id} removido com sucesso.")
    return {"mensagem": "Galpão removido com sucesso!"}, 202

# --- ENDPOINTS PARA AVIARIOS---
@app.get("/aviarios")
def getAviarios():
    logger.info("Listando todos os aviários")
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
    logger.info(f"Listando aviário pelo id: {id}")
    aviarios = buscar_por_id("tb_aviario", Aviario, id)
    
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
        
    logger.info("Aviário criado com sucesso.")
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
        
    logger.info(f"Aviário id {id} atualizado com sucesso.")
    return jsonify({"mensagem": "Aviário atualizado com sucesso!"}), 200


@app.delete("/aviarios/<int:id>")
def deleteAviarios(id: int):
    logger.info(f"Tentativa de deleção do aviário id: {id}")
    aviarios = buscar_por_id("tb_aviario", Aviario, id)
    
    if aviarios is None:
        return {"mensagem": "Não foi possível remover: O aviário informado não existe no sistema."}, 404
    
    try:
        conn = get_conn()
        cursor = conn.cursor()
        stmt = "delete from tb_aviario where id=?"
        cursor.execute(stmt, (id, ))
        conn.commit()
    except sqlite3.Error as e:
        logger.error(f"Erro ao deletar aviário: {e}")
        return {"mensagem": "Erro interno ao tentar remover o aviario."}, 500

    logger.info(f"Aviário id {id} removido com sucesso.")
    return {"mensagem": "Aviário removido com sucesso!"}, 202