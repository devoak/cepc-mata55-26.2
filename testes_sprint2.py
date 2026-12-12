"""Casos de teste do Sprint 2 (PB04 a PB12, PB36, PB37) e das proteções do domínio."""
from datetime import date

from evento import ApresentacaoMusical, ApresentacaoOnline, Exposicao, Oficina
from sistema import SistemaCEPC


def recusa(funcao):
    try:
        funcao()
    except (ValueError, AttributeError):
        return True
    return False


def teste_cadastro_e_duplicidade_pb05_pb08():
    s = SistemaCEPC()
    assert s.cadastrar_evento(Exposicao("e1", "Expo", date(2026, 5, 2), 1, 10))
    assert s.cadastrar_evento(ApresentacaoMusical("M1", "Show", date(2026, 3, 1), "Rock", 2))
    assert s.cadastrar_evento(Oficina("O1", "Oficina", date(2026, 4, 1), "Tema", "Ana", 3))
    assert not s.cadastrar_evento(Oficina("E1", "Repetido", date(2026, 4, 1), "T", "A", 1))
    assert [e.codigo for e in s.consultar_eventos()] == ["M1", "O1", "E1"]
    e = s.buscar_evento_por_codigo(" e1 ")
    assert (e.duracao, e.capacidade_maxima, e.vagas_disponiveis) == (0, 0, 0)
    assert s.buscar_evento_por_codigo("XX") is None


def teste_validacoes_rn07_rn09():
    d = date(2026, 1, 1)
    assert recusa(lambda: Exposicao("", "t", d, 1, 1))
    assert recusa(lambda: Exposicao("E", " ", d, 1, 1))
    assert recusa(lambda: Exposicao("E", "t", "01/01/2026", 1, 1))
    assert recusa(lambda: Exposicao("E", "t", d, -1, 1))
    assert recusa(lambda: Exposicao("E", "t", d, 1, 1, -5))
    for url in ("", "abc", "ftp://x.com", "http://", "http://a b"):
        assert recusa(lambda: ApresentacaoOnline("M", "t", d, "e", 1, url)), url
    e = Exposicao("E", "t", d, 1, 1)
    assert recusa(lambda: setattr(e, "codigo", "OUTRO"))  # RN01
