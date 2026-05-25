from helpers.logger import logger
from repositories.AviarioRepository import AviarioRepository
from models.Aviario import Aviario

class AviariosService():
    def __init__(self):
        self.aviarioRepository = AviarioRepository()

    def getByIdAviario(self, id):
        row = self.aviarioRepository.getByIdAviario(id)
        logger.info("Service: Lendo informações do resultado da consulta ao banco (Aviário)")
        if row is not None:
            return Aviario(row[0], row[1], row[2])
        return None

    def getAllAviarios(self):
        rows = self.aviarioRepository.getAll()
        aviarios = []
        for row in rows:
            aviario = Aviario(row[0], row[1], row[2])
            aviarios.append(aviario.toDict())
        return aviarios

    def criarAviario(self, dados):
        self.aviarioRepository.salvar(dados["nome"], dados["capacidade"])
        return {"mensagem": "Aviário criado com sucesso!"}

    def atualizarAviario(self, id, dados):
        linhas = self.aviarioRepository.atualizar(id, dados["nome"], dados["capacidade"])
        if linhas == 0:
            return None
        return {"mensagem": "Aviário atualizado com sucesso!"}

    def deletarAviario(self, id):
        existe = self.getByIdAviario(id)
        if not existe:
            return None
        self.aviarioRepository.deletar(id)
        return {"mensagem": "Aviário removido com sucesso!"}