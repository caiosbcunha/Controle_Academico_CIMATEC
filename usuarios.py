"""
usuarios.py — Responsável pela persistência de dados de login e senha.
Um módulo = uma responsabilidade clara.
"""

import csv
import os

ARQUIVO_CSV = "usuarios.csv"
CABECALHO = ["nome", "senha"]


def inicializar_arquivo():
    """Cria o arquivo CSV com cabeçalho padrão se ele não existir."""
    if not os.path.exists(ARQUIVO_CSV):
        with open(ARQUIVO_CSV, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(CABECALHO)


def carregar_usuarios():
    """Lê o CSV e retorna um dicionário {nome: senha_hash}."""
    usuarios = {}
    inicializar_arquivo()
    with open(ARQUIVO_CSV, mode="r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                usuarios[row["nome"]] = row["senha"]
            except KeyError:
                pass  # Linha corrompida — ignora
    return usuarios


def cadastrar_usuario(nome, senha):
    """Adiciona um novo usuário ao CSV com a senha em hash.

    Retorna True se cadastrado com sucesso, False se o usuário já existe.
    """
    inicializar_arquivo()
    usuarios = carregar_usuarios()
    if nome in usuarios:
        return False  # Usuário já existe — cadastro duplicado evitado

    with open(ARQUIVO_CSV, mode="a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([nome, senha])
    return True


def verificar_usuario(login, senha):
    """Verifica se o login e senha correspondem a um usuário existente.

    A comparação é feita com o hash da senha digitada.
    """
    usuarios = carregar_usuarios()
    return usuarios.get(login) == senha