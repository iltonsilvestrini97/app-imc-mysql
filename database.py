import os
import mysql.connector
from mysql.connector import Error


def obter_conexao():
    return mysql.connector.connect(
        host=os.getenv("MYSQL_HOST", "localhost"),
        port=int(os.getenv("MYSQL_PORT", "3306")),
        user=os.getenv("MYSQL_USER", "root"),
        password=os.getenv("MYSQL_PASSWORD", "SUA_SENHA_AQUI"),
        database=os.getenv("MYSQL_DATABASE", "imc_db"),
    )


def inserir_avaliacao(nome_paciente: str, peso_kg: float, altura_m: float, imc: float, classificacao: str) -> None:
    sql = """
        INSERT INTO avaliacoes_imc (nome_paciente, peso_kg, altura_m, imc, classificacao)
        VALUES (%s, %s, %s, %s, %s)
    """
    valores = (nome_paciente, peso_kg, altura_m, imc, classificacao)
    conexao = None
    cursor = None
    try:
        conexao = obter_conexao()
        cursor = conexao.cursor()
        cursor.execute(sql, valores)
        conexao.commit()
    except Error as erro:
        raise RuntimeError(f"Erro ao salvar no MySQL: {erro}") from erro
    finally:
        if cursor is not None:
            cursor.close()
        if conexao is not None and conexao.is_connected():
            conexao.close()


def listar_avaliacoes() -> list[tuple]:
    sql = """
        SELECT id, nome_paciente, peso_kg, altura_m, imc, classificacao, criado_em
        FROM avaliacoes_imc
        ORDER BY id DESC
    """
    conexao = None
    cursor = None
    try:
        conexao = obter_conexao()
        cursor = conexao.cursor()
        cursor.execute(sql)
        return cursor.fetchall()
    except Error as erro:
        raise RuntimeError(f"Erro ao consultar registros no MySQL: {erro}") from erro
    finally:
        if cursor is not None:
            cursor.close()
        if conexao is not None and conexao.is_connected():
            conexao.close()