from flask import Blueprint, request, jsonify
import psycopg2
from marshmallow import ValidationError

from models.Galpao import GalpaoSchema
from services.GalpaoService import GalpoesService
from helpers.logger import logger

galpao_bp = Blueprint('galpao', __name__, url_prefix='/galpoes')
galpoesService = GalpoesService()

@galpao_bp.get("/<int:id>")
def getByIdGalpoes(id: int):
    logger.info(f"Controller: Buscando galpão pelo id: {id}")
    try:
        galpao = galpoesService.getByIdGalpao(id)
        if galpao is None:
            return {"mensagem": "O galpão não foi encontrado"}, 404
        return galpao.toDict(), 200
    except psycopg2.Error as e:
        logger.error(e)
        return {"erro": "Erro interno no banco de dados"}, 500

@galpao_bp.get("/")
def getGalpoes():
    logger.info("Controller: Listando todos os galpões")
    try:
        galpoes = galpoesService.getAllGalpoes()
        return jsonify(galpoes), 200
    except psycopg2.Error as e:
        logger.error(e)
        return {"erro": "Erro interno no banco de dados"}, 500

@galpao_bp.post("/")
def postGalpoes():
    try:
        galpaoJson = request.get_json()
        schema = GalpaoSchema()
        dados_validados = schema.load(galpaoJson)
        mensagem = galpoesService.criarGalpao(dados_validados)
        return jsonify(mensagem), 201
    except ValidationError as err:
        return jsonify(err.messages), 400
    except psycopg2.Error as e:
        logger.error(e)
        return {"erro": "Erro interno no banco de dados"}, 500

@galpao_bp.put("/<int:id>")
def putGalpoes(id: int):
    try:
        galpaoJson = request.get_json()
        schema = GalpaoSchema()
        dados_validados = schema.load(galpaoJson)
        resultado = galpoesService.atualizarGalpao(id, dados_validados)
        if resultado is None:
            return {"erro": "Galpão não encontrado."}, 404
        return jsonify(resultado), 200
    except ValidationError as err:
        return jsonify(err.messages), 400
    except psycopg2.Error as e:
        logger.error(e)
        return {"erro": "Erro interno no banco de dados"}, 500

@galpao_bp.delete("/<int:id>")
def deleteGalpoes(id: int):
    logger.info(f"Controller: Deletando galpão id: {id}")
    try:
        resultado = galpoesService.deletarGalpao(id)
        if resultado is None:
            return {"mensagem": "Não foi possível remover: O galpão informado não existe no sistema."}, 404
        return jsonify(resultado), 202
    except psycopg2.Error as e:
        logger.error(e)
        return {"erro": "Erro interno no banco de dados"}, 500