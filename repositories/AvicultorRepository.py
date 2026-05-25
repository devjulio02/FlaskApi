from helpers.database import get_conn
from helpers.logger import logger

class AvicultorRepository():
    def getByIdAvicultor(self, id):
        conn = get_conn()
        cursor = conn.cursor()
        logger.info("Repositório: Preparando statement para buscar por ID.")
        stmt = "select * from tb_avicultor where id=?"
        cursor.execute(stmt, (id, ))
        return cursor.fetchone()

    def getAll(self):
        conn = get_conn()
        cursor = conn.cursor()
        logger.info("Repositório: Buscando todos os avicultores.")
        cursor.execute("select * from tb_avicultor")
        return cursor.fetchall()

    def salvar(self, nome, nascimento, cpf, caf):
        conn = get_conn()
        cursor = conn.cursor()
        logger.info("Repositório: Inserindo novo avicultor.")
        cursor.execute(
            "INSERT INTO tb_avicultor(nome, nascimento, cpf, caf) VALUES(?, ?, ?, ?)",
            (nome, nascimento, cpf, caf)
        )
        conn.commit()

    def atualizar(self, id, nome, nascimento, cpf, caf):
        conn = get_conn()
        cursor = conn.cursor()
        logger.info(f"Repositório: Atualizando avicultor {id}.")
        cursor.execute(
            "UPDATE tb_avicultor SET nome = ?, nascimento = ?, cpf = ?, caf = ? WHERE id = ?",
            (nome, nascimento, cpf, caf, id)
        )
        conn.commit()
        return cursor.rowcount

    def deletar(self, id):
        conn = get_conn()
        cursor = conn.cursor()
        logger.info(f"Repositório: Deletando avicultor {id}.")
        cursor.execute("delete from tb_avicultor where id=?", (id, ))
        conn.commit()