"""
persistencia.py — Responsável pela leitura e gravação de dados em CSV.
Um módulo = uma responsabilidade clara.
"""

import csv
import os
from model import Disciplina

ARQUIVO_CSV = "dados.csv"
CABECALHO = ["nome", "av1", "av2", "av3", "edag", "media", "situacao", "nota_final", "media_final"]

def inicializar_arquivo():
    """Cria o arquivo CSV com cabeçalho padrão se ele não existir."""
    if not os.path.exists(ARQUIVO_CSV):
        with open(ARQUIVO_CSV, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(CABECALHO)

def carregar_dados(historico):
    """Lê o CSV e adiciona as disciplinas ao HistoricoAcademico."""
    inicializar_arquivo()
    with open(ARQUIVO_CSV, mode="r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                d = Disciplina(
                    row["nome"],
                    float(row["av1"]),
                    float(row["av2"]),
                    float(row["av3"]),
                    float(row["edag"])
                )
                nota_final = float(row["nota_final"])
                if nota_final > 0:
                    d.registrar_prova_final(nota_final)
                historico.adicionar_disciplina(d)
            except (ValueError, KeyError):
                pass  # Linha corrompida — ignora

def salvar_dados(historico):
    """Reescreve o CSV com todas as disciplinas atuais do histórico."""
    with open(ARQUIVO_CSV, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(CABECALHO)
        for d in historico.disciplinas:
            writer.writerow([
                d.nome, d.av1, d.av2, d.av3, d.edag,
                d.media, d.situacao, d.nota_final, d.media_final
            ])