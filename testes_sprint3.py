"""Casos de teste dos fluxos do Sprint 3 (PB13 a PB20). Execute: python testes_sprint3.py"""
from datetime import date

from inscricao import StatusInscricao
from evento import ApresentacaoMusical, ApresentacaoOnline, Exposicao, Oficina
from participante import Participante
from sistema import SistemaCEPC


def esperar_erro(funcao, trecho):
    try:
        funcao()
    except ValueError as erro:
        assert trecho in str(erro), f"mensagem inesperada: {erro}"
        return
    raise AssertionError(f"era esperado ValueError contendo '{trecho}'")


class Insc:
    """Atalho de teste: inscrições de um participante pelo código."""

    def __init__(self, sistema, cod):
        self.sistema, self.cod = sistema, cod

    def realizar_inscricao(self, cod_evento):
        return self.sistema.realizar_inscricao(self.cod, cod_evento)


def vagas(sistema, cod_evento):
    return sistema.buscar_evento_por_codigo(cod_evento).vagas_disponiveis


def novo_cenario():
    sistema = SistemaCEPC()
    adm = sistema
    adm.cadastrar_evento(Oficina("O1", "Oficina de Cerâmica", date(2026, 5, 10), "Cerâmica", "Ana", 4, 120, 2))
    adm.cadastrar_evento(Exposicao("E1", "Expo Modernista", date(2026, 4, 1), 2, 30, 60, 0))
    adm.cadastrar_evento(
        ApresentacaoOnline("M1", "Show de Jazz", date(2026, 6, 1), "Jazz", 4, "https://x.com/live", 90, 10)
    )
    return sistema, adm


def teste_cadastro_participante():  # PB13, PB14, PB15
    sistema, adm = novo_cenario()
    assert adm.consultar_participantes() == []
    assert adm.cadastrar_participante(Participante("p1", "Zeca", "zeca@x.com", "7199")) is True
    assert adm.cadastrar_participante(Participante("P1", "Outro", "o@x.com", "7100")) is False  # PB14
    assert adm.cadastrar_participante(Participante("P2", "Ana", "ana@x.com", "7188")) is True
    nomes = [p.nome for p in adm.consultar_participantes()]
    assert nomes == ["Ana", "Zeca"], nomes
    esperar_erro(lambda: Participante("", "A", "a@x.com", "1"), "código")
    esperar_erro(lambda: Participante("P9", " ", "a@x.com", "1"), "nome")
    esperar_erro(lambda: Participante("P9", "A", "", "1"), "e-mail")
    esperar_erro(lambda: Participante("P9", "A", "sem-arroba", "1"), "formato")
    esperar_erro(lambda: Participante("P9", "A", "a@b", "1"), "formato")
    esperar_erro(lambda: Participante("P9", "A", "a@x.com", ""), "telefone")


def teste_inscricao_regras():  # PB16 a PB20
    sistema, adm = novo_cenario()
    for cod, nome in (("P1", "Ana"), ("P2", "Bia"), ("P3", "Caio")):
        adm.cadastrar_participante(Participante(cod, nome, f"{cod}@x.com", "71"))
    p1, p2, p3 = (Insc(sistema, c) for c in ("P1", "P2", "P3"))

    # PB16 + PB19: inscrição gerada com código e data
    i1 = p1.realizar_inscricao("o1")
    assert i1.codigo == "INS0001" and i1.data_inscricao == date.today() and i1.ativa
    assert vagas(sistema, "O1") == 1

    # PB18: mesma pessoa, mesmo evento
    esperar_erro(lambda: p1.realizar_inscricao("O1"), "já possui inscrição")
    assert vagas(sistema, "O1") == 1

    # mesma pessoa em outro evento é permitido
    i2 = p1.realizar_inscricao("M1")
    assert i2.codigo == "INS0002"

    # PB17: evento lotado
    p2.realizar_inscricao("O1")
    esperar_erro(lambda: p3.realizar_inscricao("O1"), "lotado")
    assert vagas(sistema, "O1") == 0

    # capacidade zero = sem vagas
    esperar_erro(lambda: p1.realizar_inscricao("E1"), "lotado")

    # evento inexistente
    esperar_erro(lambda: p1.realizar_inscricao("XX"), "não foi encontrado")

    # PB20: códigos de inscrição únicos
    codigos = [i.codigo for i in sistema.consultar_inscricoes()]
    assert len(codigos) == len(set(codigos)) == 3, codigos

    # participante não cadastrado não consegue se inscrever
    esperar_erro(lambda: sistema.realizar_inscricao("ZZ", "M1"), "não está cadastrado")
    assert len(sistema.buscar_evento_por_codigo("M1").inscricoes_ativas) == 1


def teste_validacoes_sistema():  # UML: validarCodigoUnico / validarEmail
    sistema, adm = novo_cenario()
    assert sistema.validar_codigo_unico("o1", "evento") is False
    assert sistema.validar_codigo_unico("novo", "evento") is True
    assert sistema.validar_codigo_unico("P1", "participante") is True
    assert sistema.validar_email("a@b.com") and not sistema.validar_email("a@b")


def teste_status_e_vagas_rn08():  # só inscrições ativas ocupam vagas; cancelada é mantida
    sistema, adm = novo_cenario()
    adm.cadastrar_participante(Participante("P1", "Ana", "a@x.com", "71"))
    adm.cadastrar_participante(Participante("P2", "Bia", "b@x.com", "71"))
    i1 = sistema.realizar_inscricao("P1", "O1")
    assert i1.status == StatusInscricao.ATIVA and vagas(sistema, "O1") == 1
    assert i1.cancelar() is True and i1.cancelar() is False
    assert i1.status.value == "cancelada" and vagas(sistema, "O1") == 2
    assert len(sistema.consultar_inscricoes()) == 1  # registro mantido
    # após cancelar, o mesmo participante pode voltar a se inscrever (leitura "ativa" da RN03)
    i2 = sistema.realizar_inscricao("P1", "O1")
    assert i2.codigo != i1.codigo


def teste_transmissao_rn07():
    sistema, adm = novo_cenario()
    comum = ApresentacaoMusical("M2", "Show", date(2026, 7, 1), "Rock", 3)
    assert comum.transmissao_online is False and not hasattr(comum, "url_transmissao")
    assert sistema.buscar_evento_por_codigo("M1").transmissao_online is True


if __name__ == "__main__":
    for nome, funcao in list(globals().items()):
        if nome.startswith("teste_"):
            funcao()
            print(f"OK  {nome}")
    print("Todos os testes passaram.")
