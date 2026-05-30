"""
main.py — Ponto de entrada do sistema acadêmico.
Inicia a tela de login e, após autenticação, exibe o menu principal.
"""

import utils
import model
import persistencia
import analise_numpy as analise
import interface


def iniciar_sistema(nome_usuario):
    """Executa o sistema acadêmico após o login bem-sucedido."""
    utils.saudacao()
    print(f"  Bem-vindo, {nome_usuario}!\n")

    historico = model.HistoricoAcademico()
    persistencia.carregar_dados(historico)

    while True:
        utils.exibir_menu()
        opcao = utils.ler_opcao_menu()

        if opcao == 1:
            utils.cadastrar_disciplina(historico)
            persistencia.salvar_dados(historico)
        elif opcao == 2:
            utils.listar_disciplina(historico)
        elif opcao == 3:
            utils.alterar_notas(historico)
            persistencia.salvar_dados(historico)
        elif opcao == 4:
            utils.excluir_disciplina(historico)
            persistencia.salvar_dados(historico)
        elif opcao == 5:
            utils.lancar_nota_final(historico)
            persistencia.salvar_dados(historico)
        elif opcao == 6:
            historico.resumo_academico()
        elif opcao == 7:
            analise.exibir_array_de_medias(historico)
        elif opcao == 8:
            analise.exibir_ranking_disciplinas(historico)
        elif opcao == 9:
            analise.exibir_estatisticas_gerais(historico)
        elif opcao == 0:
            print("\n  Encerrando o sistema. Até logo!")
            break


def main():
    """Inicia a tela de login e passa o controle para o sistema."""
    interface.iniciar(iniciar_sistema)


if __name__ == "__main__":
    main()