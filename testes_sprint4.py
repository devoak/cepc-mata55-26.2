"""Casos de teste dos fluxos do Sprint 4 (PB21 a PB27). Execute: python testes_sprint4.py"""
from datetime import date

from evento import ApresentacaoMusical, ApresentacaoOnline, Oficina
from participante import Participante
from sistema import SistemaCEPC


def esperar_erro(funcao, trecho):
    try:
        funcao()
    except ValueError as erro:
        assert trecho in str(erro), f"mensagem inesperada: {erro}"
        return
    raise AssertionError(f"era esperado ValueError contendo '{trecho}'")


def cenario():
    s = SistemaCEPC()
    s.cadastrar_evento(Oficina("O1", "Oficina", date(2026, 5, 10), "Tema", "Ana", 4, 60, 2))
    s.cadastrar_evento(ApresentacaoOnline("M1", "Jazz", date(2026, 6, 1), "Jazz", 4, "https://x.com/live", 90, 5))
    s.cadastrar_evento(ApresentacaoMusical("M2", "Rock", date(2026, 7, 1), "Rock", 3, 90, 5))
    for cod, nome in (("P1", "Ana"), ("P2", "Bia"), ("P3", "Caio")):
        s.cadastrar_participante(Participante(cod, nome, f"{cod}@x.com", "71"))
    return s


def vagas(s, cod):
    return s.buscar_evento_por_codigo(cod).vagas_disponiveis


def teste_consultas_pb21_pb23():
    s = cenario()
    assert s.consultar_inscricoes_participante("P1") == []
    assert s.consultar_inscricoes_evento("O1") == []
    i1 = s.realizar_inscricao("P1", "O1")
    i2 = s.realizar_inscricao("P2", "O1")
    s.realizar_inscricao("P1", "M1")
    assert [i.codigo for i in s.consultar_inscricoes_participante("P1")] == ["INS0001", "INS0003"]
    assert [i.codigo for i in s.consultar_inscricoes_evento("O1")] == [i1.codigo, i2.codigo]
    # HU-A09: inscrições ativas + vagas = capacidade
    ev = s.buscar_evento_por_codigo("O1")
    assert len(s.consultar_inscricoes_evento("O1")) + ev.vagas_disponiveis == ev.capacidade_maxima
    esperar_erro(lambda: s.consultar_inscricoes_evento("XX"), "não foi encontrado")
    esperar_erro(lambda: s.consultar_inscricoes_participante("ZZ"), "não está cadastrado")


def teste_cancelamento_admin_pb24_pb25():
    s = cenario()
    i1 = s.realizar_inscricao("P1", "O1")
    s.realizar_inscricao("P2", "O1")
    assert vagas(s, "O1") == 0
    s.cancelar_inscricao("ins0001")
    assert i1.status.value == "cancelada" and vagas(s, "O1") == 1       # PB25
    assert i1 in s.consultar_inscricoes()                                 # registro mantido
    assert i1 not in s.consultar_inscricoes_evento("O1")                  # fora das ativas
    assert i1 in s.consultar_inscricoes_participante("P1")                # aparece como cancelada
    esperar_erro(lambda: s.cancelar_inscricao("INS0001"), "já está cancelada")
    esperar_erro(lambda: s.cancelar_inscricao("INS9999"), "não foi encontrada")
    # vaga liberada pode ser ocupada por outro participante
    s.realizar_inscricao("P3", "O1")
    assert vagas(s, "O1") == 0


def teste_cancelamento_proprio_pb22():
    s = cenario()
    s.realizar_inscricao("P1", "O1")
    esperar_erro(lambda: s.cancelar_inscricao_propria("P2", "INS0001"), "entre as suas inscrições")
    esperar_erro(lambda: s.cancelar_inscricao_propria("P1", "INS7777"), "entre as suas inscrições")
    assert vagas(s, "O1") == 1                       # nada mudou
    s.cancelar_inscricao_propria("p1", "ins0001")
    assert vagas(s, "O1") == 2
    esperar_erro(lambda: s.cancelar_inscricao_propria("P1", "INS0001"), "já está cancelada")
    # após cancelar, pode se inscrever novamente (RN03 lida como "inscrição ativa")
    assert s.realizar_inscricao("P1", "O1").codigo == "INS0002"


def teste_link_transmissao_pb26_pb27():
    s = cenario()
    esperar_erro(lambda: s.obter_link_transmissao("P1", "M1"), "acesso negado")   # sem inscrição
    s.realizar_inscricao("P1", "M1")
    assert s.obter_link_transmissao("p1", "m1") == "https://x.com/live"            # PB26
    esperar_erro(lambda: s.obter_link_transmissao("P2", "M1"), "acesso negado")   # outro participante
    s.cancelar_inscricao("INS0001")
    esperar_erro(lambda: s.obter_link_transmissao("P1", "M1"), "acesso negado")   # RN08: cancelada
    s.realizar_inscricao("P1", "M2")
    esperar_erro(lambda: s.obter_link_transmissao("P1", "M2"), "não possui transmissão")
    esperar_erro(lambda: s.obter_link_transmissao("P1", "O1"), "não possui transmissão")
    esperar_erro(lambda: s.obter_link_transmissao("P1", "XX"), "não foi encontrado")
    esperar_erro(lambda: s.obter_link_transmissao("ZZ", "M1"), "não está cadastrado")


if __name__ == "__main__":
    for nome, funcao in list(globals().items()):
        if nome.startswith("teste_"):
            funcao()
            print(f"OK  {nome}")
    print("Todos os testes passaram.")
