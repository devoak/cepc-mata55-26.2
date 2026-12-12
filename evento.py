from abc import ABC, abstractmethod
from datetime import date, datetime
from urllib.parse import urlparse


class Evento(ABC):
    def __init__(
        self,
        codigo,
        titulo,
        data_realizacao,
        duracao=0,
        capacidade_maxima=0,
    ):
        if not isinstance(codigo, str) or not codigo.strip():
            raise ValueError("O código do evento é obrigatório.")
        self._codigo = codigo.strip().upper()  # somente leitura (RN01)
        self._inscricoes = []
        self.titulo = titulo
        self.data_realizacao = data_realizacao
        self.duracao = duracao
        self.capacidade_maxima = capacidade_maxima

    @property
    def codigo(self):
        return self._codigo

    @property
    def titulo(self):
        return self._titulo

    @titulo.setter
    def titulo(self, valor):
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O título do evento é obrigatório.")
        self._titulo = valor.strip()

    @property
    def data_realizacao(self):
        return self._data_realizacao

    @data_realizacao.setter
    def data_realizacao(self, valor):
        if not isinstance(valor, date) or isinstance(valor, datetime):
            raise ValueError("A data de realização deve ser uma data válida.")
        self._data_realizacao = valor

    @property
    def duracao(self):
        return self._duracao

    @duracao.setter
    def duracao(self, valor):
        if isinstance(valor, bool) or not isinstance(valor, int) or valor < 0:
            raise ValueError("A duração deve ser um número inteiro não negativo.")
        self._duracao = valor

    @property
    def capacidade_maxima(self):
        return self._capacidade_maxima

    @capacidade_maxima.setter
    def capacidade_maxima(self, valor):
        if isinstance(valor, bool) or not isinstance(valor, int) or valor < 0:
            raise ValueError("A capacidade máxima deve ser um número inteiro não negativo.")
        if valor < len(self.inscricoes_ativas):
            raise ValueError("A capacidade não pode ser menor que o número de inscrições ativas.")
        self._capacidade_maxima = valor

    @property
    def inscricoes_ativas(self):
        return [inscricao for inscricao in self._inscricoes if inscricao.ativa]

    @property
    def vagas_disponiveis(self):
        # Somente inscrições ativas ocupam vagas (RN08)
        return self._capacidade_maxima - len(self.inscricoes_ativas)

    def verificar_disponibilidade(self):
        return self.vagas_disponiveis > 0

    def possui_inscricao_ativa(self, participante):
        for inscricao in self._inscricoes:
            if inscricao.ativa and inscricao.participante == participante:
                return True
        return False

    def adicionar_inscricao(self, inscricao):
        # RN02 e RN03 também são protegidas no próprio domínio
        if (
            inscricao.evento is not self
            or not self.verificar_disponibilidade()
            or self.possui_inscricao_ativa(inscricao.participante)
        ):
            return False
        self._inscricoes.append(inscricao)
        return True

    @property
    @abstractmethod
    def categoria(self):
        pass

    @abstractmethod
    def calcular_custo_producao(self):
        # Cada categoria aplica sua própria regra de custo (PB28 a PB30)
        pass

    def get_custo_formatado(self):
        """Custo em reais com duas casas decimais, ex.: R$ 1.250,50."""
        valor = f"{self.calcular_custo_producao():,.2f}"
        valor = valor.replace(",", "X").replace(".", ",").replace("X", ".")
        return f"R$ {valor}"

    def get_detalhes(self):
        data_formatada = self._data_realizacao.strftime("%d/%m/%Y")
        return (
            f"Código: {self._codigo}\n"
            f"Título: {self._titulo}\n"
            f"Categoria: {self.categoria}\n"
            f"Data de realização: {data_formatada}\n"
            f"Duração (min): {self._duracao}\n"
            f"Capacidade máxima: {self._capacidade_maxima}\n"
            f"Vagas disponíveis: {self.vagas_disponiveis}"
        )

    # Sobrecarga de operadores: igualdade (PB08), ordenação por data (HU-A05) e texto
    def __eq__(self, outro):
        if isinstance(outro, Evento):
            return self._codigo == outro._codigo
        return False

    def __lt__(self, outro):
        if isinstance(outro, Evento):
            if self._data_realizacao != outro._data_realizacao:
                return self._data_realizacao < outro._data_realizacao
            return self._codigo < outro._codigo
        return NotImplemented

    def __str__(self):
        data_formatada = self._data_realizacao.strftime("%d/%m/%Y")
        return f"[{self._codigo}] {self._titulo} | Data: {data_formatada} | Categoria: {self.categoria}"

    def __repr__(self):
        return f"{self.__class__.__name__}(codigo='{self._codigo}', titulo='{self._titulo}')"


class Exposicao(Evento):
    CATEGORIA = "Exposição"
    CUSTO_POR_SALA = 500.00
    CUSTO_POR_OBRA = 100.00

    def __init__(
        self,
        codigo,
        titulo,
        data_realizacao,
        qtd_salas,
        qtd_obras,
        duracao=0,
        capacidade_maxima=0,
    ):
        super().__init__(codigo, titulo, data_realizacao, duracao, capacidade_maxima)
        self.qtd_salas = qtd_salas
        self.qtd_obras = qtd_obras

    @property
    def categoria(self):
        return self.CATEGORIA

    @property
    def qtd_salas(self):
        return self._qtd_salas

    @qtd_salas.setter
    def qtd_salas(self, valor):
        if isinstance(valor, bool) or not isinstance(valor, int) or valor < 0:
            raise ValueError("A quantidade de salas deve ser um número inteiro não negativo.")
        self._qtd_salas = valor

    @property
    def qtd_obras(self):
        return self._qtd_obras

    @qtd_obras.setter
    def qtd_obras(self, valor):
        if isinstance(valor, bool) or not isinstance(valor, int) or valor < 0:
            raise ValueError("A quantidade de obras deve ser um número inteiro não negativo.")
        self._qtd_obras = valor

    def calcular_custo_producao(self):
        # PB28: R$ 500,00 por sala utilizada + R$ 100,00 por obra exposta
        return self._qtd_salas * Exposicao.CUSTO_POR_SALA + self._qtd_obras * Exposicao.CUSTO_POR_OBRA

    def get_detalhes(self):
        base = super().get_detalhes()
        return (
            f"{base}\n"
            f"Quantidade de salas: {self._qtd_salas}\n"
            f"Quantidade de obras expostas: {self._qtd_obras}"
        )


class ApresentacaoMusical(Evento):
    CATEGORIA = "Apresentação Musical"
    CUSTO_POR_ARTISTA = 800.00

    def __init__(
        self,
        codigo,
        titulo,
        data_realizacao,
        estilo_musical,
        qtd_artistas,
        duracao=0,
        capacidade_maxima=0,
    ):
        super().__init__(codigo, titulo, data_realizacao, duracao, capacidade_maxima)
        self.estilo_musical = estilo_musical
        self.qtd_artistas = qtd_artistas

    @property
    def categoria(self):
        return self.CATEGORIA

    @property
    def estilo_musical(self):
        return self._estilo_musical

    @estilo_musical.setter
    def estilo_musical(self, valor):
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O estilo musical é obrigatório.")
        self._estilo_musical = valor.strip()

    @property
    def qtd_artistas(self):
        return self._qtd_artistas

    @qtd_artistas.setter
    def qtd_artistas(self, valor):
        if isinstance(valor, bool) or not isinstance(valor, int) or valor < 0:
            raise ValueError("A quantidade de artistas deve ser um número inteiro não negativo.")
        self._qtd_artistas = valor

    @property
    def transmissao_online(self):
        # Apresentação comum não tem transmissão (RN07); ApresentacaoOnline sobrescreve
        return False

    def calcular_custo_producao(self):
        # PB29: R$ 800,00 por artista participante (também vale para ApresentacaoOnline)
        return self._qtd_artistas * ApresentacaoMusical.CUSTO_POR_ARTISTA

    def get_detalhes(self):
        base = super().get_detalhes()
        status_transmissao = "Sim" if self.transmissao_online else "Não"
        return (
            f"{base}\n"
            f"Estilo musical: {self._estilo_musical}\n"
            f"Quantidade de artistas: {self._qtd_artistas}\n"
            f"Transmissão on-line: {status_transmissao}"
        )


class ApresentacaoOnline(ApresentacaoMusical):
    def __init__(
        self,
        codigo,
        titulo,
        data_realizacao,
        estilo_musical,
        qtd_artistas,
        url_transmissao,
        duracao=0,
        capacidade_maxima=0,
    ):
        super().__init__(
            codigo=codigo,
            titulo=titulo,
            data_realizacao=data_realizacao,
            estilo_musical=estilo_musical,
            qtd_artistas=qtd_artistas,
            duracao=duracao,
            capacidade_maxima=capacidade_maxima,
        )
        self.url_transmissao = url_transmissao

    @property
    def transmissao_online(self):
        return True

    @property
    def url_transmissao(self):
        return self._url_transmissao

    @url_transmissao.setter
    def url_transmissao(self, valor):
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O endereço eletrônico de transmissão é obrigatório.")
        if not ApresentacaoOnline.url_valida(valor):
            raise ValueError("O endereço de transmissão deve começar com http:// ou https://.")
        self._url_transmissao = valor.strip()

    @staticmethod
    def url_valida(texto):
        texto = texto.strip()
        partes = urlparse(texto)
        return partes.scheme in ("http", "https") and bool(partes.netloc) and " " not in texto

    def obter_link_transmissao(self):
        return self._url_transmissao


class Oficina(Evento):
    CATEGORIA = "Oficina"
    CUSTO_POR_HORA_PRATICA = 120.00

    def __init__(
        self,
        codigo,
        titulo,
        data_realizacao,
        tema,
        instrutor,
        horas_praticas,
        duracao=0,
        capacidade_maxima=0,
    ):
        super().__init__(codigo, titulo, data_realizacao, duracao, capacidade_maxima)
        self.tema = tema
        self.instrutor = instrutor
        self.horas_praticas = horas_praticas

    @property
    def categoria(self):
        return self.CATEGORIA

    @property
    def tema(self):
        return self._tema

    @tema.setter
    def tema(self, valor):
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O tema da oficina é obrigatório.")
        self._tema = valor.strip()

    @property
    def instrutor(self):
        return self._instrutor

    @instrutor.setter
    def instrutor(self, valor):
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O nome do instrutor responsável é obrigatório.")
        self._instrutor = valor.strip()

    @property
    def horas_praticas(self):
        return self._horas_praticas

    @horas_praticas.setter
    def horas_praticas(self, valor):
        if isinstance(valor, bool) or not isinstance(valor, int) or valor < 0:
            raise ValueError("As horas de atividades práticas devem ser um número inteiro não negativo.")
        self._horas_praticas = valor

    def calcular_custo_producao(self):
        # PB30: R$ 120,00 por hora de atividade prática
        return self._horas_praticas * Oficina.CUSTO_POR_HORA_PRATICA

    def get_detalhes(self):
        base = super().get_detalhes()
        return (
            f"{base}\n"
            f"Tema: {self._tema}\n"
            f"Instrutor responsável: {self._instrutor}\n"
            f"Horas de atividades práticas: {self._horas_praticas}h"
        )
