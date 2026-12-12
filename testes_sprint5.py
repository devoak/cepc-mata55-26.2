"""Casos de teste dos custos de produção do Sprint 5 (PB28 a PB30). Execute: python testes_sprint5.py"""
from datetime import date

from evento import ApresentacaoMusical, ApresentacaoOnline, Exposicao, Oficina
from sistema import SistemaCEPC


def esperar_erro(funcao, trecho):
    try:
        funcao()
    except ValueError as erro:
        assert trecho in str(erro)
        return
    raise AssertionError("era esperado ValueError")


def cenario():
    s = SistemaCEPC()
    s.cadastrar_evento(Exposicao("E1", "Expo", date(2026, 4, 1), 3, 25))
    s.cadastrar_evento(ApresentacaoMusical("M1", "Show", date(2026, 6, 1), "Rock", 4))
    s.cadastrar_evento(ApresentacaoOnline("M2", "Live", date(2026, 6, 2), "Jazz", 2, "http://x"))
    s.cadastrar_evento(Oficina("O1", "Oficina", date(2026, 5, 1), "Cerâmica", "Ana", 6))
    s.cadastrar_evento(Exposicao("E0", "Vazia", date(2026, 4, 2), 0, 0))
    return s


def teste_custos_por_categoria():
    s = cenario()
    assert s.estimar_custo_evento("E1") == 3 * 500 + 25 * 100 == 4000.00   # PB28
    assert s.estimar_custo_evento("M1") == 4 * 800 == 3200.00              # PB29
    assert s.estimar_custo_evento("m2") == 2 * 800 == 1600.00              # online herda a regra
    assert s.estimar_custo_evento("O1") == 6 * 120 == 720.00               # PB30
    assert s.estimar_custo_evento("E0") == 0.0


def teste_formatacao_reais():
    s = cenario()
    assert s.buscar_evento_por_codigo("E1").get_custo_formatado() == "R$ 4.000,00"
    assert s.buscar_evento_por_codigo("O1").get_custo_formatado() == "R$ 720,00"
    assert s.buscar_evento_por_codigo("E0").get_custo_formatado() == "R$ 0,00"
    grande = Exposicao("E9", "Grande", date(2026, 1, 1), 1000, 5)
    assert grande.get_custo_formatado() == "R$ 500.500,00"


def teste_evento_inexistente():
    esperar_erro(lambda: cenario().estimar_custo_evento("XX"), "não foi encontrado")


if __name__ == "__main__":
    for nome, funcao in list(globals().items()):
        if nome.startswith("teste_"):
            funcao()
            print(f"OK  {nome}")
    print("Todos os testes passaram.")
