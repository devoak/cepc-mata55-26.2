class Participante:
    """Participante do CEPC (PB13 a PB15).

    Código, nome, e-mail e telefone são obrigatórios e o e-mail deve ter formato válido.
    """

    def __init__(self, codigo, nome, email, telefone):
        self.codigo = codigo
        self.nome = nome
        self.email = email
        self.telefone = telefone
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

    @nome.setter
    def nome(self, valor):
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O nome do participante é obrigatório.")
        self._nome = valor.strip()

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, valor):
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O e-mail do participante é obrigatório.")
        if not Participante.email_valido(valor):
            raise ValueError("O e-mail informado não tem um formato válido.")
        self._email = valor.strip()

    @property
    def telefone(self):
        return self._telefone

    @telefone.setter
    def telefone(self, valor):
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O telefone do participante é obrigatório.")
        self._telefone = valor.strip()

    @property
    def inscricoes(self):
        # Retorna uma cópia para preservar o encapsulamento da lista interna
        return list(self._inscricoes)

    @staticmethod
    def email_valido(texto):
        """Validação simples de formato: algo@dominio.ext, sem espaços."""
        if not isinstance(texto, str):
            return False
        texto = texto.strip()
        if not texto or " " in texto or texto.count("@") != 1:
            return False
        usuario, dominio = texto.split("@")
        if not usuario or not dominio:
            return False
        if "." not in dominio or dominio.startswith(".") or dominio.endswith("."):
            return False
        return ".." not in dominio

    def get_informacao(self):
        return f"[{self._codigo}] {self._nome}"

    def get_detalhes(self):
        return (
            f"Código: {self._codigo}\n"
            f"Nome: {self._nome}\n"
            f"E-mail: {self._email}\n"
            f"Telefone: {self._telefone}"
        )

    def adicionar_inscricao(self, inscricao):
        self._inscricoes.append(inscricao)

    # Sobrecarga de operadores: igualdade por código (PB14), ordenação por nome e texto
    def __eq__(self, outro):
        if isinstance(outro, Participante):
            return self._codigo == outro._codigo
        return False

    def __lt__(self, outro):
        if isinstance(outro, Participante):
            nome_a, nome_b = self._nome.lower(), outro._nome.lower()
            if nome_a != nome_b:
                return nome_a < nome_b
            return self._codigo < outro._codigo
        return NotImplemented

    def __str__(self):
        return self.get_informacao()

    def __repr__(self):
        return f"Participante(codigo='{self._codigo}', nome='{self._nome}')"
