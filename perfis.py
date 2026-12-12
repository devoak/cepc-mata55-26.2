from abc import ABC, abstractmethod
from evento import ApresentacaoOnline


class InterfaceAdm(ABC):
    @abstractmethod
    def cadastrar_evento(self, evento):
        pass

    @abstractmethod
    def consultar_eventos(self):
        pass

    @abstractmethod
    def consultar_dados_evento(self, codigo):
        pass

    @abstractmethod
    def consultar_vagas_evento(self, codigo):
        pass


class InterfaceParticipante(ABC):
    @abstractmethod
    def consultar_programacao(self):
        pass

    @abstractmethod
    def consultar_dados_evento(self, codigo_evento):
        pass

    @abstractmethod
    def consultar_disponibilidade_vagas(self, codigo_evento):
        pass


class Adm(InterfaceAdm):
    def __init__(self, codigo, nome, sistema):
        self._codigo = codigo
        self._nome = nome
        self._sistema = sistema

    @property
    def codigo(self):
        return self._codigo

    @property
    def nome(self):
        return self._nome

    def cadastrar_evento(self, evento):
        return self._sistema.cadastrar_evento(evento)

    def consultar_eventos(self):
        return self._sistema.consultar_eventos()

    def consultar_dados_evento(self, codigo):
        evento = self._sistema.buscar_evento_por_codigo(codigo)
        if evento is None:
            return None

        detalhes = evento.get_detalhes()
        # Critério HU-A06: administrador visualiza o endereço quando há transmissão
        if isinstance(evento, ApresentacaoOnline):
            detalhes += f"\nEndereço de transmissão: {evento.obter_link_transmissao()}"
        return detalhes

    def consultar_vagas_evento(self, codigo):
        evento = self._sistema.buscar_evento_por_codigo(codigo)
        if evento is None:
            return None
        return evento.vagas_disponiveis


class AcessoParticipante(InterfaceParticipante):
    def __init__(self, participante, sistema):
        self._participante = participante
        self._sistema = sistema

    @property
    def codigo(self):
        return self._participante.codigo

    @property
    def nome(self):
        return self._participante.nome

    def consultar_programacao(self):
        return self._sistema.consultar_eventos()

    def consultar_dados_evento(self, codigo_evento):
        evento = self._sistema.buscar_evento_por_codigo(codigo_evento)
        if evento is None:
            return None

        detalhes = evento.get_detalhes()
        if evento.verificar_disponibilidade():
            situacao = "Disponível (há vagas)"
        else:
            situacao = "Indisponível (sem vagas no momento)"

        detalhes += f"\nSituação das vagas: {situacao}"

        # Respeita a regra de acesso às transmissões on-line (link não exposto na consulta pública)
        if isinstance(evento, ApresentacaoOnline):
            detalhes += "\nAcesso à transmissão: link restrito a participantes inscritos"
        return detalhes

    def consultar_disponibilidade_vagas(self, codigo_evento):
        evento = self._sistema.buscar_evento_por_codigo(codigo_evento)
        if evento is None:
            return None
        return evento.vagas_disponiveis
