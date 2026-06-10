import psycopg2
from helpers.logger import logger
from helpers.enviroment import enviroment

# Puxando as credenciais seguras do .env
DATABASE_NAME = enviroment.get("DB_NAME")
DATABASE_USER = enviroment.get("DB_USER")
DATABASE_PASS = enviroment.get("DB_PASSWORD")
DATABASE_PORT = enviroment.get("DB_PORT")
DATABASE_HOST = enviroment.get("DB_HOST")

conn = None
try:
    # 1 - Abrir a conexão
    conn = psycopg2.connect(
        database=DATABASE_NAME,
        user=DATABASE_USER,
        password=DATABASE_PASS,
        host=DATABASE_HOST, 
        port=DATABASE_PORT
    )
    logger.info("Conectou ao banco de dados PostgreSQL")
    
    # 2 - Recuperar o cursor
    cursor = conn.cursor()

    # 3 - Preparar a consultar: query | statement
    # Atenção: O psycopg2 usa apenas .execute() para ler o arquivo, diferente do sqlite que usava executescript()
    with open('schema.sql', mode='r') as file:
        cursor.execute(file.read())
        
    logger.info("Criou as tabelas com sucesso!")

    # 4.1 - Iterar nos resultados: resultset.
    # 4.2 - Confirmar operação.
    conn.commit()

except psycopg2.Error as e:
    logger.error(f"Erro no banco de dados: {e}")

finally:
    # 5 - Fechar a conexão
    if conn:
        conn.close()