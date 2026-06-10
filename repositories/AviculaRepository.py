from helpers.database import get_conn
from helpers.logger import logger

class AviculaRepository():
    def getByIdAvicula(self, id):
        conn = get_conn()
        cursor = conn.cursor()
        logger.info("Repositório: Preparando statement para buscar ávicula por ID.")
        stmt = "select * from tb_avicula where id=%s"
        cursor.execute(stmt, (id, ))
        return cursor.fetchone()

    def getAll(self):
        conn = get_conn()
        cursor = conn.cursor()
        logger.info("Repositório: Buscando todas as áviculas.")
        cursor.execute("select * from tb_avicula")
        return cursor.fetchall()

    def salvar(self, endereco, territorio):
        conn = get_conn()
        cursor = conn.cursor()
        logger.info("Repositório: Inserindo nova ávicula.")
        cursor.execute(
            "INSERT INTO tb_avicula(endereco, territorio) VALUES(%s, %s)",
            (endereco, territorio)
        )
        conn.commit()

    def atualizar(self, id, endereco, territorio):
        conn = get_conn()
        cursor = conn.cursor()
        logger.info(f"Repositório: Atualizando ávicula {id}.")
        cursor.execute(
            "UPDATE tb_avicula SET endereco = %s, territorio = %s WHERE id = %s",
            (endereco, territorio, id)
        )
        conn.commit()
        return cursor.rowcount

    def deletar(self, id):
        conn = get_conn()
        cursor = conn.cursor()
        logger.info(f"Repositório: Deletando ávicula {id}.")
        cursor.execute("delete from tb_avicula where id=%s", (id, ))
        conn.commit()