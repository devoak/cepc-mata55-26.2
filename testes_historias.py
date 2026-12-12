"""Valida os critérios de aceitação das HU-A01 a HU-A10 pela própria interface de texto."""
import builtins
import io
from contextlib import redirect_stdout

from evento import ApresentacaoOnline
from interface_administrador import InterfaceAdministrador
from interface_participante import InterfaceParticipante
from main import criar_sistema
from menu_inicial import MenuInicial


def rodar(funcao, *respostas):
    """Executa um fluxo com entradas simuladas e devolve o que foi impresso."""
    fila, original, saida = list(respostas), builtins.input, io.StringIO()

    def entrada_falsa(mensagem=""):
        print(mensagem)
        assert fila, f"o fluxo pediu mais entradas do que o previsto: {mensagem}"
        return fila.pop(0)

    builtins.input = entrada_falsa
    try:
        with redirect_stdout(saida):
            funcao()
    finally:
        builtins.input = original
    assert not fila, f"entradas não utilizadas: {fila}"
    return saida.getvalue()


def novo():
    s = criar_sistema()
    return s, InterfaceAdministrador(s)


def teste_hu_a01_exposicao():
    s, adm = novo()
    t = rodar(adm.cadastrar_exposicao, "", "E1", "", "Expo", "31/02/2026", "10/05/2026",
              "-1", "", "", "-2", "2", "30")
    assert "obrigatório" in t and "Data inválida" in t and "negativos" in t and "sucesso" in t
    e = s.buscar_evento_por_codigo("E1")
    assert (e.duracao, e.capacidade_maxima, e.qtd_salas, e.qtd_obras) == (0, 0, 2, 30)
    assert "Categoria: Exposição" in rodar(adm.consultar_programacao)
    assert "já está em uso" in rodar(adm.cadastrar_exposicao, "e1")


def teste_hu_a02_apresentacao():
    s, adm = novo()
    t = rodar(adm.cadastrar_apresentacao_musical, "M1", "Show", "01/06/2026", "90", "50",
              "Jazz", "4", "S", "", "sem-url", "https://x.com/live")
    assert "Endereço inválido" in t and "sucesso" in t
    assert isinstance(s.buscar_evento_por_codigo("M1"), ApresentacaoOnline)
    rodar(adm.cadastrar_apresentacao_musical, "M2", "Show", "01/06/2026", "", "", "Rock", "3", "N")
    assert not hasattr(s.buscar_evento_por_codigo("M2"), "url_transmissao")
    assert "já está em uso" in rodar(adm.cadastrar_apresentacao_musical, "M1")


def teste_hu_a03_oficina():
    s, adm = novo()
    t = rodar(adm.cadastrar_oficina, "O1", "Barro", "01/06/2026", "", "", "Cerâmica", "", "Ana", "4")
    assert "obrigatório" in t and "sucesso" in t
    assert "Categoria: Oficina" in rodar(adm.consultar_programacao)
    assert "já está em uso" in rodar(adm.cadastrar_oficina, "O1")


def teste_hu_a04_perfis():
    s = criar_sistema(demo=True)
    t = rodar(MenuInicial(s).iniciar_aplicacao, "1", "0", "2", "P001", "0", "0")
    admin, participante = t.split("Identificação do Participante")
    assert "MENU DO ADMINISTRADOR" in admin and "Cadastrar participante" in admin
    assert "Cadastrar" not in participante.split("MENU DO PARTICIPANTE")[1]
    assert t.count("Retornando à escolha de perfil") == 2
    assert "não encontrado" in rodar(MenuInicial(s).iniciar_aplicacao, "2", "ZZ", "0")


def teste_hu_a05_programacao():
    s, adm = novo()
    assert "Nenhum evento cadastrado" in rodar(adm.consultar_programacao)
    for cod, data in (("B", "02/02/2026"), ("A", "01/01/2026")):
        rodar(adm.cadastrar_oficina, cod, "t", data, "", "", "t", "i", "1")
    antes = [e.get_detalhes() for e in s.consultar_eventos()]
    t = rodar(adm.consultar_programacao)
    assert t.index("[A]") < t.index("[B]") and "01/01/2026" in t
    assert antes == [e.get_detalhes() for e in s.consultar_eventos()]


def teste_hu_a06_detalhes():
    s, adm = novo()
    rodar(adm.cadastrar_apresentacao_musical, "M1", "Show", "01/06/2026", "90", "50",
          "Jazz", "4", "S", "https://x.com/live")
    t = rodar(adm.consultar_detalhes_evento, "m1")
    for trecho in ("Estilo musical: Jazz", "Capacidade máxima: 50", "Vagas disponíveis: 50", "https://x.com/live"):
        assert trecho in t, trecho
    assert "não encontrado" in rodar(adm.consultar_detalhes_evento, "XX")


def teste_hu_a07_a08_participantes():
    s, adm = novo()
    assert "Nenhum participante cadastrado" in rodar(adm.consultar_participantes)
    t = rodar(adm.cadastrar_participante, "P1", "", "Ana", "", "ruim", "a@x.com", "", "7199")
    assert "obrigatório" in t and "E-mail inválido" in t and "sucesso" in t
    assert "já está em uso" in rodar(adm.cadastrar_participante, "p1")
    t = rodar(adm.consultar_participantes)
    assert all(x in t for x in ("P1", "Ana", "a@x.com", "7199")) and len(s.consultar_participantes()) == 1


def teste_hu_a09_a10_inscricoes():
    s, adm = novo()
    rodar(adm.cadastrar_oficina, "O1", "Barro", "01/06/2026", "", "2", "t", "i", "1")
    rodar(adm.cadastrar_participante, "P1", "Ana", "a@x.com", "71")
    assert "Não há inscrições" in rodar(adm.consultar_inscricoes_evento, "O1")
    assert "não encontrado" in rodar(adm.consultar_inscricoes_evento, "XX")
    rodar(InterfaceParticipante(s, "P1").realizar_inscricao, "O1")
    t = rodar(adm.consultar_inscricoes_evento, "O1")
    assert "Barro" in t and "Ana" in t and "Inscrições ativas: 1 | Capacidade: 2 | Vagas disponíveis: 1" in t
    t = rodar(adm.cancelar_inscricao, "INS0001")
    assert "cancelada com sucesso" in t and "Vagas disponíveis agora: 2" in t
    assert "já está cancelada" in rodar(adm.cancelar_inscricao, "INS0001")
    assert "não foi encontrada" in rodar(adm.cancelar_inscricao, "INS9")
    assert "Não há inscrições" in rodar(adm.consultar_inscricoes_evento, "O1")
    assert s.buscar_inscricao_por_codigo("INS0001").status.value == "cancelada"
