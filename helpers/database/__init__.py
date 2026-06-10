import psycopg2
from flask import g
from helpers.logger import logger

from helpers.application import app
from helpers.enviroment import enviroment

# Extraindo as configurações do .env de forma limpa logo no topo
DATABASE_NAME = enviroment.get("DB_NAME")
DATABASE_USER = enviroment.get("DB_USER")
DATABASE_PASS = enviroment.get("DB_PASSWORD")
DATABASE_PORT = enviroment.get("DB_PORT")
DATABASE_HOST = enviroment.get("DB_HOST")


def get_conn():
    conn = getattr(g, '_database', None)
    if conn is None:
        logger.info("Criando nova conexão com o PostgreSQL no Docker.")
        conn = g._database = psycopg2.connect(
            database=DATABASE_NAME, 
            user=DATABASE_USER, 
            password=DATABASE_PASS, 
            host=DATABASE_HOST, 
            port=DATABASE_PORT
        )
    return conn


@app.teardown_appcontext
def close_connection(exception):
    conn = getattr(g, '_database', None)
    if conn is not None:
        logger.info("Finalizando a requisição e fechando a conexão!")
        conn.close()