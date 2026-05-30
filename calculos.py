"""
calculos.py — Funções puras de cálculo acadêmico.
Sem I/O, sem dependências internas. Recebe dados, retorna resultados.
"""


def calcular_media(av1, av2, av3, edag):
    """Calcula e retorna a média parcial ponderada.

    Pesos: AV1=25%, AV2=25%, AV3=30%, EDAG=20%.
    """
    return (av1 * 0.25) + (av2 * 0.25) + (av3 * 0.30) + (edag * 0.20)


def verificar_situacao(media):
    """Retorna 'Aprovado' (>=7), 'Em Final' (>=4) ou 'Reprovado' (<4)."""
    if media >= 7:
        return "Aprovado"
    elif media >= 4:
        return "Em Final"
    else:
        return "Reprovado"


def calcular_media_final(media_parcial, nota_final):
    """Calcula e retorna a média final ponderada (parcial=60%, final=40%)."""
    return (media_parcial * 0.6) + (nota_final * 0.4)


def verificar_situacao_final(media_final):
    """Retorna 'Aprovado na final' ou 'Reprovado na final'."""
    return "Aprovado na final" if media_final >= 5 else "Reprovado na final"


def media_geral(medias):
    """Calcula recursivamente a média geral a partir de uma lista de médias.

    Recebe uma lista de floats e retorna a média aritmética simples.
    Retorna 0.0 para lista vazia.
    """
    if not medias:
        return 0.0

    def _recursao(indice, acumulado):
        if indice == len(medias):
            return acumulado / len(medias)
        return _recursao(indice + 1, acumulado + medias[indice])

    return _recursao(0, 0.0)