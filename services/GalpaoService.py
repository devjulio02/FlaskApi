from helpers.logger import logger
from repositories.GalpaoRepository import GalpaoRepository
from models.Galpao import Galpao

class GalpoesService():
    def __init__(self):
        self.galpaoRepository = GalpaoRepository()

    def getByIdGalpao(self, id):
        row = self.galpaoRepository.getByIdGalpao(id)
        logger.info("Service: Lendo informações do resultado da consulta ao banco (Galpão)")
        if row is not None:
            return Galpao(row[0], row[1], row[2], row[3])
        return None

    def getAllGalpoes(self):
        rows = self.galpaoRepository.getAll()
        galpoes = []
        for row in rows:
            galpao = Galpao(row[0], row[1], row[2], row[3])
            galpoes.append(galpao.toDict())
        return galpoes

    def criarGalpao(self, dados):
        self.galpaoRepository.salvar(dados["nome"], dados["capacidade"], dados["tipo"])
        return {"mensagem": "Galpão criado com sucesso!"}

    def atualizarGalpao(self, id, dados):
        linhas = self.galpaoRepository.atualizar(id, dados["nome"], dados["capacidade"], dados["tipo"])
        if linhas == 0:
            return None
        return {"mensagem": "Galpão atualizado com sucesso!"}

    def deletarGalpao(self, id):
        existe = self.getByIdGalpao(id)
        if not existe:
            return None
        self.galpaoRepository.deletar(id)
        return {"mensagem": "Galpão removido com sucesso!"}