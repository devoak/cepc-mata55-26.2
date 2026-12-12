class Participante:
    def __init__(self, codigo, nome="", email="", telefone=""):
        self.codigo = codigo
        self._nome = nome.strip()
        self._email = email.strip()
        self._telefone = telefone.strip()
        self._inscricoes = []

    @property
    def codigo(self):
        return self._codigo

    @codigo.setter
    def codigo(self, valor):
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O código do participante é obrigatório.")
        self._codigo = valor.strip().upper()

    @property
    def nome(self):
        return self._nome

    @property
    def email(self):
        return self._email

    @property
    def telefone(self):
        return self._telefone

    def get_informacao(self):
        nome_exibicao = self._nome if self._nome else "Não informado"
        return f"[{self._codigo}] {nome_exibicao}"

    def adicionar_inscricao(self, inscricao):
        self._inscricoes.append(inscricao)

    def remover_inscricao(self, inscricao):
        if inscricao in self._inscricoes:
            self._inscricoes.remove(inscricao)

    def __eq__(self, outro):
        if isinstance(outro, Participante):
            return self._codigo == outro._codigo
        return False

    def __str__(self):
        return self.get_informacao()
