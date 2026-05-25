from helpers.logger import logger
from repositories.AviculaRepository import AviculaRepository
from models.Avicula import Avicula

class AviculasService():
    def __init__(self):
        self.aviculaRepository = AviculaRepository()

    def getByIdAvicula(self, id):
        row = self.aviculaRepository.getByIdAvicula(id)
        logger.info("Service: Lendo informações do resultado da consulta ao banco (Ávicula)")
        if row is not None:
            return Avicula(row[0], row[1], row[2])
        return None

    def getAllAviculas(self):
        rows = self.aviculaRepository.getAll()
        aviculas = []
        for row in rows:
            avicula = Avicula(row[0], row[1], row[2])
            aviculas.append(avicula.toDict())
        return aviculas

    def criarAvicula(self, dados):
        self.aviculaRepository.salvar(dados["endereco"], dados["territorio"])
        return {"mensagem": "Ávicula criada com sucesso!"}

    def atualizarAvicula(self, id, dados):
        linhas = self.aviculaRepository.atualizar(id, dados["endereco"], dados["territorio"])
        if linhas == 0:
            return None
        return {"mensagem": "Ávicula atualizada com sucesso!"}

    def deletarAvicula(self, id):
        existe = self.getByIdAvicula(id)
        if not existe:
            return None
        self.aviculaRepository.deletar(id)
        return {"mensagem": "Ávicula removida com sucesso!"}  