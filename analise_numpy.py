"""
analise_numpy.py — Responsável exclusivamente pelas operações com NumPy.
Um módulo = uma responsabilidade clara.
"""

import numpy as np


def exibir_array_de_medias(historico):
    """Cria e exibe o array NumPy com as médias efetivas de todas as disciplinas.

    Exibe: array completo, shape e dtype.
    Aplica indexação (primeira e última média) e fatiamento (duas primeiras).
    """
    if not historico.disciplinas:
        print("\n  ⚠ Nenhuma disciplina cadastrada.")
        return

    medias = [d.media_efetiva() for d in historico.disciplinas]
    array_medias = np.array(medias)

    print("\n" + "-=-" * 4 + " ARRAY DE MÉDIAS (NumPy) " + "-=-" * 4)
    print(f"\n  Array completo : {array_medias}")
    print(f"  Shape          : {array_medias.shape}")
    print(f"  Dtype          : {array_medias.dtype}")

    print("\n  — Indexação —")
    print(f"  Primeira média (array[0])  : {array_medias[0]:.2f}")
    print(f"  Última média   (array[-1]) : {array_medias[-1]:.2f}")

    if len(array_medias) >= 2:
        print("\n  — Fatiamento —")
        print(f"  Duas primeiras médias (array[:2]): {array_medias[:2]}")

    print("-=-" * 11)


def exibir_ranking_disciplinas(historico):
    """Exibe o ranking das disciplinas ordenado da maior para a menor média.

    Utiliza np.argsort() para obter os índices ordenados.
    """
    if not historico.disciplinas:
        print("\n  ⚠ Nenhuma disciplina cadastrada.")
        return

    nomes = [d.nome for d in historico.disciplinas]
    medias = np.array([d.media_efetiva() for d in historico.disciplinas])

    # argsort() retorna índices em ordem crescente; invertemos para decrescente
    indices_ordenados = np.argsort(medias)[::-1]

    print("\n" + "-=-" * 4 + " RANKING DAS DISCIPLINAS " + "-=-" * 4)
    print(f"  {'Pos':<5} {'Disciplina':<25} {'Média':>6}")
    print("  " + "-" * 38)
    for posicao, idx in enumerate(indices_ordenados, start=1):
        print(f"  {posicao:<5} {nomes[idx]:<25} {medias[idx]:>6.2f}")
    print("-=-" * 11)

def exibir_estatisticas_gerais(historico):
    """Exibe estatísticas gerais das médias: média geral, mediana e desvio padrão."""
    if not historico.disciplinas:
        print("\n  ⚠ Nenhuma disciplina cadastrada.")
        return

    medias = np.array([d.media_efetiva() for d in historico.disciplinas])
    media_geral = np.mean(medias)
    maior_media = np.max(medias)
    menor_media = np.min(medias)
    desvio_padrao = np.std(medias)

    print("\n" + "-=-" * 4 + " ESTATÍSTICAS GERAIS " + "-=-" * 4)
    print(f"  Média Geral : {media_geral:.2f}")
    print(f"  Maior Média     : {maior_media:.2f}")
    print(f"  Menor Média     : {menor_media:.2f}")
    print(f"  Desvio Padrão: {desvio_padrao:.2f}")
    print("\n")