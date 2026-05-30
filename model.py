"""
model.py — Modelos de dados do sistema acadêmico.
Depende apenas de calculos.py (funções puras). Sem imports de utils ou main.
"""

import calculos


class Disciplina:
    """Representa uma disciplina com notas, média e situação do aluno."""

    def __init__(self, nome, av1, av2, av3, edag):
        """Inicializa a disciplina e calcula média e situação automaticamente.

        O nome é armazenado em MAIÚSCULAS para padronização e evitar duplicatas.
        """
        self.nome = nome.upper().strip()
        self.av1 = av1
        self.av2 = av2
        self.av3 = av3
        self.edag = edag
        self.nota_final = 0.0
        self.media_final = 0.0

        self.media = calculos.calcular_media(av1, av2, av3, edag)
        self.situacao = calculos.verificar_situacao(self.media)

    def atualizar_notas(self, av1, av2, av3, edag):
        """Atualiza as notas e recalcula média e situação."""
        self.av1 = av1
        self.av2 = av2
        self.av3 = av3
        self.edag = edag
        # Zera dados de final ao alterar notas
        self.nota_final = 0.0
        self.media_final = 0.0
        self.media = calculos.calcular_media(av1, av2, av3, edag)
        self.situacao = calculos.verificar_situacao(self.media)

    def registrar_prova_final(self, nota_final):
        """Registra a nota da prova final e atualiza média final e situação."""
        self.nota_final = nota_final
        self.media_final = calculos.calcular_media_final(self.media, nota_final)
        self.situacao = calculos.verificar_situacao_final(self.media_final)

    def media_efetiva(self):
        """Retorna a média que representa o desempenho final na disciplina.

        [CORREÇÃO] Usa nota_final > 0 em vez de checar o texto de situação,
        evitando quebra silenciosa caso o texto mude.
        """
        return self.media_final if self.nota_final > 0 else self.media


class HistoricoAcademico:
    """Gerencia a lista de disciplinas e gera resumos acadêmicos do aluno."""

    def __init__(self):
        """Inicializa o histórico com lista vazia de disciplinas."""
        self.disciplinas = []

    def adicionar_disciplina(self, disciplina):
        """Adiciona um objeto Disciplina ao histórico."""
        self.disciplinas.append(disciplina)

    def buscar_por_nome(self, nome):
        """Busca disciplina pelo nome (case-insensitive). Retorna o objeto ou None."""
        nome_upper = nome.upper().strip()
        for d in self.disciplinas:
            if d.nome == nome_upper:
                return d
        return None

    def remover_disciplina(self, nome):
        """Remove disciplina pelo nome. Retorna True se removida, False se não encontrada."""
        disciplina = self.buscar_por_nome(nome)
        if disciplina:
            self.disciplinas.remove(disciplina)
            return True
        return False

    def media_geral(self):
        """Calcula a média geral de todas as disciplinas cadastradas."""
        medias = [d.media_efetiva() for d in self.disciplinas]
        return calculos.media_geral(medias)

    def resumo_academico(self):
        """Exibe notas, médias e situação de todas as disciplinas cadastradas."""
        if not self.disciplinas:
            print("\n  ⚠ Nenhuma disciplina cadastrada.")
            return

        print("\n" + "-=-" * 4 + " RESUMO ACADÊMICO " + "-=-" * 4)
        for d in self.disciplinas:
            print(f"\nDisciplina : {d.nome}")
            print("Notas:")
            print(f"  AV1 : {d.av1:.2f}")
            print(f"  AV2 : {d.av2:.2f}")
            print(f"  AV3 : {d.av3:.2f}")
            print(f"  EDAG: {d.edag:.2f}")
            print(f"Média Parcial: {d.media:.2f}")
            if d.nota_final > 0:
                print(f"Nota Final   : {d.nota_final:.2f}")
                print(f"Média Final  : {d.media_final:.2f}")
            print(f"Situação     : {d.situacao.upper()}")
            print("-=-" * 10)

        if len(self.disciplinas) > 1:
            print(f"\nMédia geral de todas as disciplinas: {self.media_geral():.2f}")