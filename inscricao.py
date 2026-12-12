from datetime import date
from enum import Enum

from evento import Evento
from participante import Participante


class StatusInscricao(Enum):
    """Enumeração do UML: uma inscrição está ativa ou cancelada."""

    ATIVA = "ativa"
    CANCELADA = "cancelada"


class Inscricao:
    """Inscrição de um participante em um evento (PB16, PB19 e PB20).

    O código e a data são gerados pela aplicação no momento da inscrição.
    A inscrição referencia um único participante e um único evento.
    """

    def __init__(self, codigo, participante, evento, data_inscricao=None):
        if not isinstance(participante, Participante):
            raise TypeError("O participante da inscrição deve ser uma instância de Participante.")
        if not isinstance(evento, Evento):
            raise TypeError("O evento da inscrição deve ser uma instância de Evento.")

        self.codigo = codigo
        self._participante = participante
        self._evento = evento
        # Se a data não for informada, usa a data do momento da inscrição (PB19)
        self.data_inscricao = data_inscricao if data_inscricao is not None else date.today()
        self._status = StatusInscricao.ATIVA

    @property
    def codigo(self):
        return self._codigo

    @codigo.setter
    def codigo(self, valor):
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O código da inscrição é obrigatório.")
        self._codigo = valor.strip().upper()

    @property
    def data_inscricao(self):
        return self._data_inscricao

    @data_inscricao.setter
    def data_inscricao(self, valor):
        if not isinstance(valor, date):
            raise ValueError("A data da inscrição deve ser uma data válida.")
        self._data_inscricao = valor

    @property
    def participante(self):
        return self._participante

    @property
    def evento(self):
        return self._evento

    @property
    def status(self):
        return self._status

    @property
    def ativa(self):
        # Somente inscrições ativas ocupam vagas (RN08)
        return self._status == StatusInscricao.ATIVA

    def cancelar(self):
        """cancelarInscricao() do UML: mantém o registro, apenas muda o status (HU-A10)."""
        if not self.ativa:
            return False
        self._status = StatusInscricao.CANCELADA
        return True

    def get_detalhes(self):
        data_formatada = self._data_inscricao.strftime("%d/%m/%Y")
        return (
            f"Código da inscrição: {self._codigo}\n"
            f"Participante: {self._participante}\n"
            f"Evento: {self._evento}\n"
            f"Data da inscrição: {data_formatada}\n"
            f"Status: {self._status.value}"
        )

    # Sobrecarga de operadores: igualdade por código (PB20), ordenação por data e texto
    def __eq__(self, outro):
        if isinstance(outro, Inscricao):
            return self._codigo == outro._codigo
        return False

    def __lt__(self, outro):
        if isinstance(outro, Inscricao):
            if self._data_inscricao != outro._data_inscricao:
                return self._data_inscricao < outro._data_inscricao
            return self._codigo < outro._codigo
        return NotImplemented

    def __str__(self):
        data_formatada = self._data_inscricao.strftime("%d/%m/%Y")
        return (
            f"[{self._codigo}] {self._participante.codigo} -> {self._evento.codigo} "
            f"| Data: {data_formatada} | Status: {self._status.value}"
        )

    def __repr__(self):
        return (
            f"Inscricao(codigo='{self._codigo}', participante='{self._participante.codigo}', "
            f"evento='{self._evento.codigo}')"
        )
