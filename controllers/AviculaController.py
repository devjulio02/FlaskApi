from flask import Blueprint, request, jsonify
import psycopg2
from marshmallow import ValidationError

from models.Avicula import AviculaSchema
from services.AviculaService import AviculasService
from helpers.logger import logger

avicula_bp = Blueprint('avicula', __name__, url_prefix='/aviculas')
aviculasService = AviculasService()

@avicula_bp.get("/<int:id>")
def getByIdAviculas(id: int): 
    logger.info(f"Controller: Buscando ávicula pelo id: {id}")
    try:
        avicula = aviculasService.getByIdAvicula(id)
        if avicula is None:
            return {"mensagem": "A ávicula não foi encontrada"}, 404
        return avicula.toDict(), 200
    except psycopg2.Error as e:
        logger.error(e)
        return {"erro": "Erro interno no banco de dados"}, 500

@avicula_bp.get("/")
def getAviculas():
    logger.info("Controller: Listando todas as áviculas")
    try:
        aviculas = aviculasService.getAllAviculas()
        return jsonify(aviculas), 200
    except psycopg2.Error as e:
        logger.error(e)
        return {"erro": "Erro interno no banco de dados"}, 500

@avicula_bp.post("/")
def postAviculas():
    try:
        aviculaJson = request.get_json()
        schema = AviculaSchema()
        dados_validados = schema.load(aviculaJson)
        mensagem = aviculasService.criarAvicula(dados_validados)
        return jsonify(mensagem), 201
    except ValidationError as err:
        return jsonify(err.messages), 400
    except psycopg2.Error as e:
        logger.error(e)
        return {"erro": "Erro interno no banco de dados"}, 500

@avicula_bp.put("/<int:id>")
def putAviculas(id: int):
    try:
        aviculaJson = request.get_json()
        schema = AviculaSchema()
        dados_validados = schema.load(aviculaJson)
        resultado = aviculasService.atualizarAvicula(id, dados_validados)
        if resultado is None:
            return {"erro": "Ávicula não encontrada."}, 404
        return jsonify(resultado), 200
    except ValidationError as err:
        return jsonify(err.messages), 400
    except psycopg2.Error as e:
        logger.error(e)
        return {"erro": "Erro interno no banco de dados"}, 500

@avicula_bp.delete("/<int:id>")
def deleteAviculas(id: int):
    logger.info(f"Controller: Deletando ávicula id: {id}")
    try:
        resultado = aviculasService.deletarAvicula(id)
        if resultado is None:
            return {"mensagem": "Não foi possível remover: A ávicula informada não existe no sistema."}, 404
        return jsonify(resultado), 202
    except psycopg2.Error as e:
        logger.error(e)
        return {"erro": "Erro interno no banco de dados"}, 500