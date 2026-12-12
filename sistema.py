from evento import Evento
from participante import Participante


class SistemaCEPC:
    """Gerencia o armazenamento em memória (PB37) e as operações do CEPC."""

    def __init__(self):
        self._eventos = []
        self._participantes = []
        self._inscricoes = []

    def cadastrar_evento(self, evento):
        if not isinstance(evento, Evento):
            raise TypeError("O objeto informado deve ser uma instância de Evento.")

        # Usa a sobrecarga __eq__ de Evento para impedir código duplicado (PB08)
        if evento in self._eventos:
            return False

        self._eventos.append(evento)
        return True

    def consultar_eventos(self):
        # Usa a sobrecarga __lt__ de Evento e retorna nova lista ordenada por data
        return sorted(self._eventos)

    def buscar_evento_por_codigo(self, codigo):
        if not isinstance(codigo, str) or not codigo.strip():
            return None
        codigo_normalizado = codigo.strip().upper()
        for evento in self._eventos:
            if evento.codigo == codigo_normalizado:
                return evento
        return None

    def cadastrar_participante(self, participante):
        if not isinstance(participante, Participante):
            raise TypeError("O objeto informado deve ser uma instância de Participante.")
        if participante in self._participantes:
            return False
        self._participantes.append(participante)
        return True

    def buscar_participante_por_codigo(self, codigo):
        if not isinstance(codigo, str) or not codigo.strip():
            return None
        codigo_normalizado = codigo.strip().upper()
        for participante in self._participantes:
            if participante.codigo == codigo_normalizado:
                return participante
        return None
