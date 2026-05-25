from helpers.database import get_conn
from helpers.logger import logger

class GalpaoRepository():
    def getByIdGalpao(self, id):
        conn = get_conn()
        cursor = conn.cursor()
        logger.info("Repositório: Preparando statement para buscar galpão por ID.")
        stmt = "select * from tb_galpao where id=?"
        cursor.execute(stmt, (id, ))
        return cursor.fetchone()

    def getAll(self):
        conn = get_conn()
        cursor = conn.cursor()
        logger.info("Repositório: Buscando todos os galpões.")
        cursor.execute("select * from tb_galpao")
        return cursor.fetchall()

    def salvar(self, nome, capacidade, tipo):
        conn = get_conn()
        cursor = conn.cursor()
        logger.info("Repositório: Inserindo novo galpão.")
        cursor.execute(
            "INSERT INTO tb_galpao(nome, capacidade, tipo) VALUES(?, ?, ?)",
            (nome, capacidade, tipo)
        )
        conn.commit()

    def atualizar(self, id, nome, capacidade, tipo):
        conn = get_conn()
        cursor = conn.cursor()
        logger.info(f"Repositório: Atualizando galpão {id}.")
        cursor.execute(
            "UPDATE tb_galpao SET nome = ?, capacidade = ?, tipo = ? WHERE id = ?",
            (nome, capacidade, tipo, id)
        )
        conn.commit()
        return cursor.rowcount

    def deletar(self, id):
        conn = get_conn()
        cursor = conn.cursor()
        logger.info(f"Repositório: Deletando galpão {id}.")
        cursor.execute("delete from tb_galpao where id=?", (id, ))
        conn.commit()