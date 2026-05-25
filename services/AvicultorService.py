from helpers.logger import logger
from repositories.AvicultorRepository import AvicultorRepository
from models.Avicultor import Avicultor

class AvilcultorService():
    def __init__(self):
        self.avicultorRepository = AvicultorRepository()

    def getByIdAvicultor(self, id):
        row = self.avicultorRepository.getByIdAvicultor(id)
        logger.info("Service: Lendo informações do resultado da consulta ao banco")
        if row is not None:
            # Mantendo o desempacotamento que você já conhece
            return Avicultor(row[0], row[1], row[2], row[3], row[4])
        return None

    def getAllAvicultores(self):
        rows = self.avicultorRepository.getAll()
        avicultores = []
        for row in rows:
            avicultor = Avicultor(row[0], row[1], row[2], row[3], row[4])
            avicultores.append(avicultor.toDict())
        return avicultores

    def criarAvicultor(self, dados):
        self.avicultorRepository.salvar(
            dados["nome"], str(dados["nascimento"]), dados["cpf"], dados["caf"]
        )
        return {"mensagem": "Avicultor criado com sucesso!"}

    def atualizarAvicultor(self, id, dados):
        linhas = self.avicultorRepository.atualizar(
            id, dados["nome"], str(dados["nascimento"]), dados["cpf"], dados["caf"]
        )
        if linhas == 0:
            return None # Retorna None se não achar o ID
        return {"mensagem": "Avicultor atualizado com sucesso!"}

    def deletarAvicultor(self, id):
        # Regra de negócio: verificar se existe antes de deletar
        existe = self.getByIdAvicultor(id)
        if not existe:
            return None
        
        self.avicultorRepository.deletar(id)
        return {"mensagem": "Avicultor removido com sucesso!"}