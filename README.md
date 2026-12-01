CREATE DATABASE IF NOT EXISTS imc_db
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

USE imc_db;

CREATE TABLE IF NOT EXISTS avaliacoes_imc (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome_paciente VARCHAR(120) NOT NULL,
    peso_kg DECIMAL(5,2) NOT NULL,
    altura_m DECIMAL(4,2) NOT NULL,
    imc DECIMAL(5,2) NOT NULL,
    classificacao VARCHAR(50) NOT NULL,
    criado_em DATETIME DEFAULT CURRENT_TIMESTAMP
);

Variáveis de ambiente
A ligação lê as seguintes variáveis (com valores padrão caso não sejam definidas):

MYSQL_HOST (padrão: localhost)

MYSQL_PORT (padrão: 3306)

MYSQL_USER (padrão: root)

MYSQL_PASSWORD (padrão: SUA_SENHA_AQUI)

MYSQL_DATABASE (padrão: imc_db)

Exemplo no cmd do Windows antes de executar:

set MYSQL_PASSWORD=a_sua_palavra_passe_do_mysql

Execução
Abra o terminal na pasta app-imc-mysql e execute:

py -3 imc_app.py

No menu:

Calcular e salvar IMC de um paciente — solicita nome, peso (kg) e altura (m), calcula e classifica o IMC e grava no MySQL.

Consultar avaliações salvas — lista os registos armazenados na tabela avaliacoes_imc.

Sair — encerra a aplicação.