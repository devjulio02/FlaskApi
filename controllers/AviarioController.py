from flask import Blueprint, request, jsonify
import psycopg2 
from marshmallow import ValidationError

from models.Aviario import AviarioSchema
from services.AviarioService import AviariosService
from helpers.logger import logger

aviario_bp = Blueprint('aviario', __name__, url_prefix='/aviarios')
aviariosService = AviariosService()

@aviario_bp.get("/<int:id>")
def getByIdAviarios(id: int):
    logger.info(f"Controller: Buscando aviário pelo id: {id}")
    try:
        aviario = aviariosService.getByIdAviario(id)
        if aviario is None:
            return {"mensagem": "O aviário não foi encontrado"}, 404
        return aviario.toDict(), 200
    except psycopg2.Error as e:
        logger.error(e)
        return {"erro": "Erro interno no banco de dados"}, 500

@aviario_bp.get("/")
def getAviarios():
    logger.info("Controller: Listando todos os aviários")
    try:
        aviarios = aviariosService.getAllAviarios()
        return jsonify(aviarios), 200
    except psycopg2.Error as e:
        logger.error(e)
        return {"erro": "Erro interno no banco de dados"}, 500

@aviario_bp.post("/")
def postAviarios():
    try:
        aviarioJson = request.get_json()
        schema = AviarioSchema()
        dados_validados = schema.load(aviarioJson)
        mensagem = aviariosService.criarAviario(dados_validados)
        return jsonify(mensagem), 201
    except ValidationError as err:
        return jsonify(err.messages), 400
    except psycopg2.Error as e:
        logger.error(e)
        return {"erro": "Erro interno no banco de dados"}, 500

@aviario_bp.put("/<int:id>")
def putAviarios(id: int):
    try:
        aviarioJson = request.get_json()
        schema = AviarioSchema()
        dados_validados = schema.load(aviarioJson)
        resultado = aviariosService.atualizarAviario(id, dados_validados)
        if resultado is None:
            return {"erro": "Aviário não encontrado."}, 404
        return jsonify(resultado), 200
    except ValidationError as err:
        return jsonify(err.messages), 400
    except psycopg2.Error as e:
        logger.error(e)
        return {"erro": "Erro interno no banco de dados"}, 500

@aviario_bp.delete("/<int:id>")
def deleteAviarios(id: int):
    logger.info(f"Controller: Deletando aviário id: {id}")
    try:
        resultado = aviariosService.deletarAviario(id)
        if resultado is None:
            return {"mensagem": "Não foi possível remover: O aviário informado não existe no sistema."}, 404
        return jsonify(resultado), 202
    except psycopg2.Error as e:
        logger.error(e)
        return {"erro": "Erro interno no banco de dados"}, 500