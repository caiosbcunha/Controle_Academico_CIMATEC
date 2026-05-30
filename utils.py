"""
utils.py — Funções de interface com o usuário (I/O).
Responsável por toda leitura de dados e exibição de mensagens.
Depende apenas de model.py.
"""

from model import Disciplina


# ──────────────────────────────────────────────
#  Exibição geral
# ──────────────────────────────────────────────

def saudacao():
    """Exibe a mensagem de boas-vindas do sistema."""
    print("=" * 45)
    print("   BEM-VINDO AO SISTEMA ACADÊMICO")
    print("=" * 45)
    print("  Gerencie disciplinas, notas e situações.")
    print("=" * 45)


def exibir_menu():
    """Exibe o menu interativo principal."""
    print("\n" + "-" * 35)
    print("         MENU PRINCIPAL")
    print("-" * 35)
    print("  1. Incluir disciplina e suas notas")
    print("  2. Listar disciplina pelo nome")
    print("  3. Alterar notas de uma disciplina")
    print("  4. Excluir disciplina e suas notas")
    print("  5. Lançar nota da final")
    print("  6. Listar resumo acadêmico")
    print("  7. Exibir array de médias")
    print("  8. Mostrar ranking das disciplinas")
    print("  9. Estatísticas gerais")
    print("  0. Fim")
    print("-" * 35)


# ──────────────────────────────────────────────
#  Leitura e validação de entradas
# ──────────────────────────────────────────────

def ler_nota(label):
    """Lê e valida uma nota entre 0 e 10. Retorna o valor float."""
    while True:
        try:
            entrada = input(f"  {label} (0-10): ").strip().replace(",", ".")
            nota = float(entrada)
            if 0 <= nota <= 10:
                return nota
            print("  ⚠ A nota deve ser entre 0 e 10.")
        except ValueError:
            print("  ⚠ Entrada inválida. Digite um número (ex: 7 ou 7.5).")


def ler_opcao_menu():
    """Lê e valida a opção do menu (dígito de 0 a 9). Retorna int."""
    while True:
        entrada = input("\n  Escolha uma opção: ").strip()
        if entrada.isdigit() and 0 <= int(entrada) <= 9:
            return int(entrada)
        print("  ⚠ Opção inválida. Digite um número entre 0 e 9.")


def ler_nome_disciplina(prompt="  Nome da disciplina: "):
    """Lê e valida o nome da disciplina.

    - Não pode ser vazio.
    - Deve conter ao menos um caractere alfabético.
    - Retorna o nome em MAIÚSCULAS e sem espaços extras.
    """
    while True:
        nome = input(prompt).strip()
        if not nome:
            print("  ⚠ O nome não pode ser vazio.")
        elif not any(c.isalpha() for c in nome):
            print("  ⚠ O nome deve conter ao menos uma letra.")
        else:
            return nome.upper().strip()


def ler_notas():
    """Lê as quatro notas (AV1, AV2, AV3, EDAG) e as retorna como tupla."""
    av1  = ler_nota("AV1 ")
    av2  = ler_nota("AV2 ")
    av3  = ler_nota("AV3 ")
    edag = ler_nota("EDAG")
    return av1, av2, av3, edag


def ler_nota_final():
    """Lê e valida a nota da prova final. Retorna o valor float."""
    return ler_nota("Nota da prova final")


# ──────────────────────────────────────────────
#  Ações do menu
# ──────────────────────────────────────────────

def cadastrar_disciplina(historico):
    """Lê nome e notas e adiciona ao histórico.

    Impede o cadastro de disciplinas com nome duplicado.
    """
    nome = ler_nome_disciplina("  Nome da nova disciplina: ")

    if historico.buscar_por_nome(nome):
        print(f"  ⚠ A disciplina '{nome}' já está cadastrada.")
        return

    print(f"\n  Insira as notas de '{nome}':")
    av1, av2, av3, edag = ler_notas()

    disciplina = Disciplina(nome, av1, av2, av3, edag)
    historico.adicionar_disciplina(disciplina)
    print(f"\n  ✔ '{nome}' cadastrada — Situação: {disciplina.situacao.upper()}")


def listar_disciplina(historico):
    """Busca e exibe os dados de uma disciplina pelo nome."""
    if not historico.disciplinas:
        print("  ⚠ Nenhuma disciplina cadastrada.")
        return

    nome = ler_nome_disciplina("  Nome da disciplina a buscar: ")
    d = historico.buscar_por_nome(nome)

    if not d:
        print(f"  ⚠ Disciplina '{nome}' não encontrada.")
        return

    print(f"\n  ── {d.nome} ──")
    print(f"  AV1 : {d.av1:.2f}  |  AV2 : {d.av2:.2f}  |  AV3 : {d.av3:.2f}  |  EDAG: {d.edag:.2f}")
    print(f"  Média Parcial: {d.media:.2f}")
    if d.nota_final > 0:
        print(f"  Nota Final   : {d.nota_final:.2f}  |  Média Final: {d.media_final:.2f}")
    print(f"  Situação     : {d.situacao.upper()}")


def alterar_notas(historico):
    """Permite alterar as notas de uma disciplina existente."""
    if not historico.disciplinas:
        print("  ⚠ Nenhuma disciplina cadastrada.")
        return

    nome = ler_nome_disciplina("  Nome da disciplina a alterar: ")
    d = historico.buscar_por_nome(nome)

    if not d:
        print(f"  ⚠ Disciplina '{nome}' não encontrada.")
        return

    print(f"\n  Insira as novas notas de '{d.nome}':")
    av1, av2, av3, edag = ler_notas()
    d.atualizar_notas(av1, av2, av3, edag)

    if d.situacao == "Em Final":
        print(f"\n  '{d.nome}' — nova média {d.media:.2f}: você está em prova final.")
        nota_final = ler_nota_final()
        d.registrar_prova_final(nota_final)

    print(f"\n  ✔ Notas de '{d.nome}' atualizadas — Situação: {d.situacao.upper()}")


def excluir_disciplina(historico):
    """Remove uma disciplina do histórico pelo nome."""
    if not historico.disciplinas:
        print("  ⚠ Nenhuma disciplina cadastrada.")
        return

    print("  Disciplina(s) cadastrada(s): ")
    for cont, d in enumerate(historico.disciplinas, start=1):
        print(f"   {cont} • {d.nome}")

    escolha = input("  Qual disciplina deseja excluir? (Digite o número ou '0' para cancelar): ").strip()

    if escolha == "0":
        print("  Exclusão cancelada.")
        return

    # [CORREÇÃO] Trata entrada não-numérica que causaria ValueError
    try:
        escolha = int(escolha)
    except ValueError:
        print("  ⚠ Entrada inválida. Digite um número da lista.")
        return

    if escolha < 1 or escolha > len(historico.disciplinas):
        print("  ⚠ Número fora do intervalo.")
        return

    nome_escolhido = historico.disciplinas[escolha - 1].nome

    confirmacao = input(f"  Confirma a exclusão de '{nome_escolhido}'? (s/n): ").strip().lower()
    if confirmacao != "s":
        print("  Exclusão cancelada.")
        return

    if historico.remover_disciplina(nome_escolhido):
        print(f"  ✔ Disciplina '{nome_escolhido}' excluída com sucesso.")
    else:
        print(f"  ⚠ Disciplina '{nome_escolhido}' não encontrada.")


def lancar_nota_final(historico):
    """Lança a nota da prova final para uma disciplina 'Em Final'."""
    em_final = [d for d in historico.disciplinas if d.situacao == "Em Final"]

    if not em_final:
        print("  ⚠ Nenhuma disciplina em prova final no momento.")
        return

    print("\n  Disciplinas em prova final:")
    for d in em_final:
        print(f"    • {d.nome} — média {d.media:.2f}")

    nome = ler_nome_disciplina("  Nome da disciplina: ")
    d = historico.buscar_por_nome(nome)

    if not d:
        print(f"  ⚠ Disciplina '{nome}' não encontrada.")
        return

    if d.situacao != "Em Final":
        print(f"  ⚠ '{d.nome}' não está em prova final (situação: {d.situacao.upper()}).")
        return

    nota_final = ler_nota_final()
    d.registrar_prova_final(nota_final)
    print(f"\n  ✔ '{d.nome}' — Média final: {d.media_final:.2f} — Situação: {d.situacao.upper()}")