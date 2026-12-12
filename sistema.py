from evento import ApresentacaoOnline, Evento
from inscricao import Inscricao
from participante import Participante


class SistemaCEPC:
    """Gerencia o armazenamento em memória (PB37) e as regras de negócio do CEPC.

    Conforme o UML, eventos, participantes e inscrições ficam em dicionários
    indexados pelo código de identificação.
    """

    TIPO_EVENTO = "evento"
    TIPO_PARTICIPANTE = "participante"
    TIPO_INSCRICAO = "inscricao"

    def __init__(self):
        self._eventos = {}
        self._participantes = {}
        self._inscricoes = {}
        self._contador_inscricoes = 0

    @staticmethod
    def _normalizar(codigo):
        if not isinstance(codigo, str) or not codigo.strip():
            return None
        return codigo.strip().upper()

    # ------------------- VALIDAÇÕES (UML: validarCodigoUnico / validarEmail) -------------------

    def validar_codigo_unico(self, codigo, tipo):
        """True se o código ainda não está em uso para o tipo informado (RN01, PB08, PB14, PB20)."""
        colecoes = {
            SistemaCEPC.TIPO_EVENTO: self._eventos,
            SistemaCEPC.TIPO_PARTICIPANTE: self._participantes,
            SistemaCEPC.TIPO_INSCRICAO: self._inscricoes,
        }
        if tipo not in colecoes:
            raise ValueError(f"Tipo de código desconhecido: {tipo}")
        chave = self._normalizar(codigo)
        return chave is not None and chave not in colecoes[tipo]

    def validar_email(self, email):
        return Participante.email_valido(email)

    # ------------------- EVENTOS (Sprint 2) -------------------

    def cadastrar_evento(self, evento):
        if not isinstance(evento, Evento):
            raise TypeError("O objeto informado deve ser uma instância de Evento.")
        if not self.validar_codigo_unico(evento.codigo, SistemaCEPC.TIPO_EVENTO):
            return False  # PB08
        self._eventos[evento.codigo] = evento
        return True

    def consultar_eventos(self):
        # Usa a sobrecarga __lt__ de Evento e retorna nova lista ordenada por data
        return sorted(self._eventos.values())

    def buscar_evento_por_codigo(self, codigo):
        chave = self._normalizar(codigo)
        return self._eventos.get(chave) if chave else None

    # ------------------- PARTICIPANTES (Sprint 3: PB13, PB14, PB15) -------------------

    def cadastrar_participante(self, participante):
        if not isinstance(participante, Participante):
            raise TypeError("O objeto informado deve ser uma instância de Participante.")
        if not self.validar_codigo_unico(participante.codigo, SistemaCEPC.TIPO_PARTICIPANTE):
            return False  # PB14
        self._participantes[participante.codigo] = participante
        return True

    def consultar_participantes(self):
        # Usa a sobrecarga __lt__ de Participante; retorna nova lista (não altera os dados)
        return sorted(self._participantes.values())

    def buscar_participante_por_codigo(self, codigo):
        chave = self._normalizar(codigo)
        return self._participantes.get(chave) if chave else None

    # ------------------- INSCRIÇÕES (Sprint 3: PB16 a PB20) -------------------

    def buscar_inscricao_por_codigo(self, codigo):
        chave = self._normalizar(codigo)
        return self._inscricoes.get(chave) if chave else None

    def consultar_inscricoes(self):
        # Usa a sobrecarga __lt__ de Inscricao (ordem de data); não altera os dados
        return sorted(self._inscricoes.values())

    def _gerar_codigo_inscricao(self):
        # Código sequencial gerado pela aplicação (PB19); o laço garante que nunca
        # será devolvido um código já existente (PB20).
        while True:
            self._contador_inscricoes += 1
            codigo = f"INS{self._contador_inscricoes:04d}"
            if self.validar_codigo_unico(codigo, SistemaCEPC.TIPO_INSCRICAO):
                return codigo

    def realizar_inscricao(self, cod_participante, cod_evento):
        """Cria a inscrição aplicando as regras de negócio (UML: realizarInscricao).

        Retorna a Inscricao criada ou levanta ValueError com o motivo da recusa.
        """
        participante = self.buscar_participante_por_codigo(cod_participante)
        if participante is None:
            raise ValueError("o participante não está cadastrado.")
        evento = self.buscar_evento_por_codigo(cod_evento)
        if evento is None:
            raise ValueError("o evento não foi encontrado.")

        # Inscrição única por evento (PB18 / RN03)
        if evento.possui_inscricao_ativa(participante):
            raise ValueError("o participante já possui inscrição neste evento.")

        # Capacidade (PB17 / RN02). Capacidade zero significa evento sem vagas.
        if not evento.verificar_disponibilidade():
            raise ValueError("o evento está lotado (não há vagas disponíveis).")

        # Identificação e data geradas automaticamente (PB19), código único (PB20)
        inscricao = Inscricao(self._gerar_codigo_inscricao(), participante, evento)

        evento.adicionar_inscricao(inscricao)
        participante.adicionar_inscricao(inscricao)
        self._inscricoes[inscricao.codigo] = inscricao
        return inscricao

    # ------------------- ACOMPANHAMENTO (Sprint 4: PB21 a PB25) -------------------

    def consultar_inscricoes_participante(self, cod_participante):
        """PB21: todas as inscrições do participante (ativas e canceladas), por data."""
        participante = self.buscar_participante_por_codigo(cod_participante)
        if participante is None:
            raise ValueError("o participante não está cadastrado.")
        return sorted(participante.inscricoes)

    def consultar_inscricoes_evento(self, cod_evento):
        """PB23 / HU-A09: inscrições ativas do evento, por data (não altera dados)."""
        evento = self.buscar_evento_por_codigo(cod_evento)
        if evento is None:
            raise ValueError("o evento não foi encontrado.")
        return sorted(evento.inscricoes_ativas)

    def cancelar_inscricao(self, cod_inscricao):
        """PB24 / PB25: cancela pelo código. O registro é mantido com status 'cancelada'.

        As vagas são recalculadas a partir das inscrições ativas, então a
        disponibilidade do evento é atualizada automaticamente (RN04 / RN08).
        """
        inscricao = self.buscar_inscricao_por_codigo(cod_inscricao)
        if inscricao is None:
            raise ValueError("a inscrição não foi encontrada.")
        if not inscricao.cancelar():
            raise ValueError("a inscrição já está cancelada.")
        return inscricao

    def cancelar_inscricao_propria(self, cod_participante, cod_inscricao):
        """PB22: o participante só cancela inscrições que são dele."""
        participante = self.buscar_participante_por_codigo(cod_participante)
        if participante is None:
            raise ValueError("o participante não está cadastrado.")
        inscricao = self.buscar_inscricao_por_codigo(cod_inscricao)
        # Mesma mensagem para código inexistente e de outro participante (não expõe dados alheios)
        if inscricao is None or inscricao.participante != participante:
            raise ValueError("a inscrição não foi encontrada entre as suas inscrições.")
        return self.cancelar_inscricao(cod_inscricao)

    # ------------------- TRANSMISSÃO (Sprint 4: PB26, PB27) -------------------

    def obter_link_transmissao(self, cod_participante, cod_evento):
        """PB26 / PB27 / RN05: o link só é entregue a participante com inscrição ativa."""
        participante = self.buscar_participante_por_codigo(cod_participante)
        if participante is None:
            raise ValueError("o participante não está cadastrado.")
        evento = self.buscar_evento_por_codigo(cod_evento)
        if evento is None:
            raise ValueError("o evento não foi encontrado.")
        if not isinstance(evento, ApresentacaoOnline):
            raise ValueError("este evento não possui transmissão on-line.")
        if not evento.possui_inscricao_ativa(participante):
            raise ValueError("acesso negado: é preciso ter inscrição ativa neste evento.")
        return evento.obter_link_transmissao()

    # ------------------- CUSTOS (Sprint 5: PB28 a PB30) -------------------

    def estimar_custo_evento(self, cod_evento):
        """Custo estimado de produção; a regra depende da categoria do evento (polimorfismo)."""
        evento = self.buscar_evento_por_codigo(cod_evento)
        if evento is None:
            raise ValueError("o evento não foi encontrado.")
        return evento.calcular_custo_producao()
