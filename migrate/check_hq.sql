DROP DATABASE IF EXISTS check_hq;
CREATE DATABASE check_hq;
USE check_hq;

CREATE TABLE tb_usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    login VARCHAR(100) NOT NULL UNIQUE,
    senha VARCHAR(100) NOT NULL
);

CREATE TABLE tb_edicoes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    titulo VARCHAR(150) NOT NULL,
    numero_edicao INT NOT NULL,
    editora VARCHAR(100) NOT NULL,
    ano INT NOT NULL,
    artista_capa VARCHAR(150),
    usuario_id INT,

    FOREIGN KEY (usuario_id) REFERENCES tb_usuarios(id)
);
