CREATE DATABASE IF NOT EXISTS check_hq;
USE check_hq;

CREATE TABLE IF NOT EXISTS tb_usuarios (
    login INT AUTO_INCREMENT PRIMARY KEY,
    senha VARCHAR(100) NOT NULL
);

CREATE TABLE IF NOT EXISTS tb_edicoes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    titulo VARCHAR(150) NOT NULL,
    numero_edicao INT NOT NULL,
    editora VARCHAR(100) NOT NULL,
    ano INT NOT NULL,
    artista_capa VARCHAR(150)
    PRIMARY KEY (id),
    FOREIGN KEY (login) references with tb_usuarios
);