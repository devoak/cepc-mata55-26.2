"""Casos de teste das consultas externas do Sprint 6 (PB31 e PB32). Execute: python testes_sprint6.py"""
import json
from datetime import date
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from api_externa import ServidorConsultaExterna

from consulta_externa import ConsultaExterna
from evento import ApresentacaoOnline, Oficina
from participante import Participante
from sistema import SistemaCEPC


def cenario():
    s = SistemaCEPC()
    s.cadastrar_evento(Oficina("O1", "Oficina", date(2026, 5, 10), "Tema", "Ana", 4, 120, 1))
    s.cadastrar_evento(Oficina("O0", "Sem vagas", date(2026, 5, 11), "Tema", "Ana", 4))
    s.cadastrar_evento(ApresentacaoOnline("M1", "Jazz", date(2026, 6, 1), "Jazz", 4, "https://x.com/live", 90, 5))
    s.cadastrar_participante(Participante("P1", "Ana", "a@x.com", "71"))
    return s, ConsultaExterna(s)


def teste_dados_basicos_pb31():
    s, ext = cenario()
    d = ext.consultar_dados_basicos_evento("o1")
    assert d == {"codigo": "O1", "titulo": "Oficina", "categoria": "Oficina",
                 "data_realizacao": date(2026, 5, 10), "duracao": 120, "capacidade_maxima": 1}
    # não vaza dados restritos (RN05) nem objetos do domínio
    d = ext.consultar_dados_basicos_evento("M1")
    assert "https://x.com/live" not in str(d) and "url_transmissao" not in d
    # somente leitura: alterar o retorno não afeta o evento
    d["titulo"] = "HACK"
    assert s.buscar_evento_por_codigo("M1").titulo == "Jazz"
    assert not hasattr(ext, "cadastrar_evento") and not hasattr(ext, "realizar_inscricao")


def teste_vagas_pb32():
    s, ext = cenario()
    assert ext.consultar_quantidade_vagas("O1") == 1 and ext.existe_vaga("O1") is True
    assert ext.consultar_quantidade_vagas("O0") == 0 and ext.existe_vaga("O0") is False
    s.realizar_inscricao("P1", "O1")
    assert ext.consultar_quantidade_vagas("O1") == 0 and ext.existe_vaga("O1") is False
    s.cancelar_inscricao("INS0001")
    assert ext.consultar_quantidade_vagas("O1") == 1 and ext.existe_vaga("O1") is True
    assert len(s.consultar_inscricoes()) == 1  # consultas externas não alteram nada


def teste_evento_inexistente():
    _, ext = cenario()
    for consulta in (ext.consultar_dados_basicos_evento, ext.consultar_quantidade_vagas, ext.existe_vaga):
        try:
            consulta("XX")
        except ValueError as erro:
            assert "não foi encontrado" in str(erro)
        else:
            raise AssertionError("era esperado ValueError")


def teste_api_http_somente_leitura():
    s, _ = cenario()
    servidor = ServidorConsultaExterna(s, porta=0)
    servidor.iniciar()
    try:
        base = servidor.endereco
        assert json.load(urlopen(base + "/eventos/o1"))["data_realizacao"] == "2026-05-10"
        assert json.load(urlopen(base + "/eventos/O1/vagas")) == {"quantidade_vagas": 1, "existe_vaga": True}
        assert "x.com" not in urlopen(base + "/eventos/M1").read().decode()
        for requisicao, status in ((base + "/eventos/XX", 404), (Request(base + "/eventos/O1", method="DELETE"), 405)):
            try:
                urlopen(requisicao)
            except HTTPError as erro:
                assert erro.code == status
            else:
                raise AssertionError("era esperado erro HTTP")
    finally:
        servidor.parar()


if __name__ == "__main__":
    for nome, funcao in list(globals().items()):
        if nome.startswith("teste_"):
            funcao()
            print(f"OK  {nome}")
    print("Todos os testes passaram.")
