-- Tabela de avicultores
CREATE TABLE IF NOT EXISTS tb_avicultor(
    id SERIAL PRIMARY KEY,
    nome TEXT NOT NULL,
    nascimento DATE NOT NULL,
    cpf VARCHAR(11) NOT NULL UNIQUE,
    caf VARCHAR(10) NOT NULL
);

-- Tabela de aviários
CREATE TABLE IF NOT EXISTS tb_aviario(
    id SERIAL PRIMARY KEY,
    nome TEXT NOT NULL,
    capacidade INTEGER NOT NULL
);

-- Tabela de áviculas
CREATE TABLE IF NOT EXISTS tb_avicula(
    id SERIAL PRIMARY KEY,
    endereco TEXT NOT NULL,
    territorio TEXT NOT NULL
);

-- Tabela de galpões
CREATE TABLE IF NOT EXISTS tb_galpao(
    id SERIAL PRIMARY KEY,
    nome TEXT NOT NULL,
    capacidade INTEGER NOT NULL,
    tipo TEXT NOT NULL
);