-- Tabela de avicultores
CREATE TABLE IF NOT EXISTS tb_avicultor(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
	nascimento DATE NOT NULL,
    cpf VARCHAR(11) NOT NULL UNIQUE,
	caf VARCHAR(10) NOT NULL
);

-- Tabela de avicula
CREATE TABLE IF NOT EXISTS tb_avicula (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    endereco TEXT NOT NULL,
    territorio REAL NOT NULL
);

-- Tabela de galpao
CREATE TABLE IF NOT EXISTS tb_galpao (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    capacidade INTEGER NOT NULL,
    tipo TEXT NOT NULL
);

-- Tabela de aviario
CREATE TABLE IF NOT EXISTS tb_aviario (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    capacidade INTEGER NOT NULL
);