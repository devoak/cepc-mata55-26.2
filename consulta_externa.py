class ConsultaExterna:
    """Porta de acesso de sistemas externos ao CEPC, somente para leitura (PB31 e PB32).

    Composição: guarda uma referência ao SistemaCEPC, mas só expõe consultas.
    Devolve valores simples (dicionário, inteiro, booleano) e nunca os objetos do
    domínio, de modo que o sistema externo não consegue alterar eventos nem
    inscrições. Também não expõe o link de transmissão (RN05), participantes,
    inscrições ou custos.
    """

    def __init__(self, sistema):
        self._sistema = sistema

    def _buscar_evento(self, codigo_evento):
        evento = self._sistema.buscar_evento_por_codigo(codigo_evento)
        if evento is None:
            raise ValueError("o evento não foi encontrado.")
        return evento

    def consultar_dados_basicos_evento(self, codigo_evento):
        """PB31: dados básicos do evento (uma cópia, somente leitura)."""
        evento = self._buscar_evento(codigo_evento)
        return {
            "codigo": evento.codigo,
            "titulo": evento.titulo,
            "categoria": evento.categoria,
            "data_realizacao": evento.data_realizacao,
            "duracao": evento.duracao,
            "capacidade_maxima": evento.capacidade_maxima,
        }

    def consultar_quantidade_vagas(self, codigo_evento):
        """PB32: quantidade de vagas disponíveis."""
        return self._buscar_evento(codigo_evento).vagas_disponiveis

    def existe_vaga(self, codigo_evento):
        """PB32: indica se ainda existe vaga para inscrição."""
        return self._buscar_evento(codigo_evento).verificar_disponibilidade()
