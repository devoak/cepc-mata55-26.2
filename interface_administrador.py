import entrada
from evento import ApresentacaoMusical, ApresentacaoOnline, Exposicao, Oficina
from participante import Participante


class InterfaceAdministrador:
    """«boundary» do UML: única porta de entrada das funções de gestão (HU-A04)."""

    def __init__(self, sistema):
        self._sistema = sistema

    def exibir_menu_gestao(self):
        print("\nAcesso concedido: Administrador CEPC")
        while True:
            print("\n=== MENU DO ADMINISTRADOR ===")
            print("1 - Cadastrar Exposição")
            print("2 - Cadastrar Apresentação Musical")
            print("3 - Cadastrar Oficina")
            print("4 - Consultar programação de eventos")
            print("5 - Consultar detalhes de um evento")
            print("6 - Cadastrar participante")
            print("7 - Consultar participantes cadastrados")
            print("8 - Consultar inscrições de um evento")
            print("9 - Cancelar uma inscrição")
            print("10 - Estimar custo de produção de um evento")
            print("0 - Encerrar sessão e trocar de perfil")

            opcao = input("Escolha uma opção: ").strip()

            if opcao == "1":
                self.cadastrar_exposicao()
            elif opcao == "2":
                self.cadastrar_apresentacao_musical()
            elif opcao == "3":
                self.cadastrar_oficina()
            elif opcao == "4":
                self.consultar_programacao()
            elif opcao == "5":
                self.consultar_detalhes_evento()
            elif opcao == "6":
                self.cadastrar_participante()
            elif opcao == "7":
                self.consultar_participantes()
            elif opcao == "8":
                self.consultar_inscricoes_evento()
            elif opcao == "9":
                self.cancelar_inscricao()
            elif opcao == "10":
                self.estimar_custo_evento()
            elif opcao == "0":
                return
            else:
                print("Opção inválida. Tente novamente.")

    # ------------------- EVENTOS (Sprint 2) -------------------

    def _ler_dados_gerais_evento(self):
        """Lê os dados comuns; devolve None se o código já estiver em uso (PB08)."""
        codigo = entrada.ler_texto_obrigatorio("Código do evento: ")
        if not self._sistema.validar_codigo_unico(codigo, "evento"):
            print(
                f"\nCadastro recusado: o código '{codigo.strip().upper()}' "
                "já está em uso por outro evento."
            )
            return None
        titulo = entrada.ler_texto_obrigatorio("Título do evento: ")
        data_realizacao = entrada.ler_data("Data de realização (DD/MM/AAAA): ")
        duracao = entrada.ler_inteiro_nao_negativo("Duração em minutos [Enter para 0]: ", opcional=True)
        capacidade = entrada.ler_inteiro_nao_negativo("Capacidade máxima [Enter para 0]: ", opcional=True)
        return codigo, titulo, data_realizacao, duracao, capacidade

    def cadastrar_exposicao(self):
        print("\n--- Cadastro de Exposição ---")
        try:
            dados = self._ler_dados_gerais_evento()
            if dados is None:
                return
            codigo, titulo, data_realizacao, duracao, capacidade = dados
            qtd_salas = entrada.ler_inteiro_nao_negativo("Quantidade de salas utilizadas: ")
            qtd_obras = entrada.ler_inteiro_nao_negativo("Quantidade de obras expostas: ")

            evento = Exposicao(codigo, titulo, data_realizacao, qtd_salas, qtd_obras, duracao, capacidade)
            self._finalizar_cadastro_evento(evento)
        except ValueError as erro:
            print(f"Não foi possível concluir o cadastro: {erro}")

    def cadastrar_apresentacao_musical(self):
        print("\n--- Cadastro de Apresentação Musical ---")
        try:
            dados = self._ler_dados_gerais_evento()
            if dados is None:
                return
            codigo, titulo, data_realizacao, duracao, capacidade = dados
            estilo = entrada.ler_texto_obrigatorio("Estilo musical: ")
            qtd_artistas = entrada.ler_inteiro_nao_negativo("Quantidade de artistas participantes: ")

            if entrada.ler_sim_nao("Haverá transmissão on-line? (S/N): "):
                url = entrada.ler_url(
                    "Endereço eletrônico (URL) da transmissão: ", ApresentacaoOnline.url_valida
                )
                evento = ApresentacaoOnline(
                    codigo, titulo, data_realizacao, estilo, qtd_artistas, url, duracao, capacidade
                )
            else:
                evento = ApresentacaoMusical(
                    codigo, titulo, data_realizacao, estilo, qtd_artistas, duracao, capacidade
                )
            self._finalizar_cadastro_evento(evento)
        except ValueError as erro:
            print(f"Não foi possível concluir o cadastro: {erro}")

    def cadastrar_oficina(self):
        print("\n--- Cadastro de Oficina ---")
        try:
            dados = self._ler_dados_gerais_evento()
            if dados is None:
                return
            codigo, titulo, data_realizacao, duracao, capacidade = dados
            tema = entrada.ler_texto_obrigatorio("Tema da oficina: ")
            instrutor = entrada.ler_texto_obrigatorio("Nome do instrutor responsável: ")
            horas = entrada.ler_inteiro_nao_negativo("Quantidade de horas práticas: ")

            evento = Oficina(codigo, titulo, data_realizacao, tema, instrutor, horas, duracao, capacidade)
            self._finalizar_cadastro_evento(evento)
        except ValueError as erro:
            print(f"Não foi possível concluir o cadastro: {erro}")

    def _finalizar_cadastro_evento(self, evento):
        if self._sistema.cadastrar_evento(evento):
            print(f"\nCadastro realizado com sucesso: {evento}")
        else:
            print(f"\nCadastro recusado: o código '{evento.codigo}' já está em uso por outro evento.")

    def consultar_programacao(self):
        print("\n--- Programação de Eventos Cadastrados (Ordem de Data) ---")
        eventos = self._sistema.consultar_eventos()
        if not eventos:
            print("Nenhum evento cadastrado no momento.")
            return
        for evento in eventos:
            print(f"- {evento}")

    def consultar_detalhes_evento(self):
        print("\n--- Consultar Detalhes do Evento (Administrador) ---")
        codigo = entrada.ler_texto_obrigatorio("Informe o código do evento: ")
        evento = self._sistema.buscar_evento_por_codigo(codigo)
        if evento is None:
            print(f"Evento com código '{codigo.strip().upper()}' não encontrado.")
            return

        detalhes = evento.get_detalhes()
        # HU-A06: o administrador visualiza o endereço quando há transmissão
        if isinstance(evento, ApresentacaoOnline):
            detalhes += f"\nEndereço de transmissão: {evento.obter_link_transmissao()}"
        print("\n" + detalhes)

    # ------------------- PARTICIPANTES (Sprint 3: PB13, PB14, PB15) -------------------

    def cadastrar_participante(self):
        print("\n--- Cadastro de Participante ---")
        try:
            codigo = entrada.ler_texto_obrigatorio("Código do participante: ")
            if not self._sistema.validar_codigo_unico(codigo, "participante"):
                print(
                    f"\nCadastro recusado: o código '{codigo.strip().upper()}' "
                    "já está em uso por outro participante."
                )
                return
            nome = entrada.ler_texto_obrigatorio("Nome: ")
            email = entrada.ler_email("E-mail: ", self._sistema.validar_email)
            telefone = entrada.ler_texto_obrigatorio("Telefone: ")

            participante = Participante(codigo, nome, email, telefone)
            if self._sistema.cadastrar_participante(participante):
                print(f"\nCadastro realizado com sucesso: {participante}")
            else:
                print(
                    f"\nCadastro recusado: o código '{participante.codigo}' "
                    "já está em uso por outro participante."
                )
        except ValueError as erro:
            print(f"Não foi possível concluir o cadastro: {erro}")

    def consultar_participantes(self):
        print("\n--- Participantes Cadastrados ---")
        participantes = self._sistema.consultar_participantes()
        if not participantes:
            print("Nenhum participante cadastrado no momento.")
            return
        for participante in participantes:
            print(
                f"- [{participante.codigo}] {participante.nome} "
                f"| E-mail: {participante.email} | Telefone: {participante.telefone}"
            )

    # ------------------- INSCRIÇÕES (Sprint 4: PB23, PB24, PB25) -------------------

    def consultar_inscricoes_evento(self):
        print("\n--- Inscrições de um Evento ---")
        codigo = entrada.ler_texto_obrigatorio("Informe o código do evento: ")
        try:
            inscricoes = self._sistema.consultar_inscricoes_evento(codigo)
        except ValueError:
            print(f"Evento com código '{codigo.strip().upper()}' não encontrado.")
            return

        evento = self._sistema.buscar_evento_por_codigo(codigo)
        print(f"\nEvento: {evento.titulo}")
        if not inscricoes:
            print("Não há inscrições ativas para este evento.")
        else:
            for inscricao in inscricoes:
                data_formatada = inscricao.data_inscricao.strftime("%d/%m/%Y")
                print(
                    f"- [{inscricao.codigo}] {inscricao.participante.nome} "
                    f"({inscricao.participante.codigo}) | Inscrito em: {data_formatada}"
                )
        print(
            f"Inscrições ativas: {len(inscricoes)} | Capacidade: {evento.capacidade_maxima} "
            f"| Vagas disponíveis: {evento.vagas_disponiveis}"
        )

    def cancelar_inscricao(self):
        print("\n--- Cancelamento de Inscrição ---")
        codigo = entrada.ler_texto_obrigatorio("Informe o código da inscrição: ")
        try:
            inscricao = self._sistema.cancelar_inscricao(codigo)
        except ValueError as erro:
            print(f"Não foi possível realizar a operação: {erro}")
            return

        print(f"\nInscrição {inscricao.codigo} cancelada com sucesso (status: {inscricao.status.value}).")
        print(
            f"Evento: {inscricao.evento.titulo} | "
            f"Vagas disponíveis agora: {inscricao.evento.vagas_disponiveis}"
        )

    # ------------------- CUSTOS (Sprint 5: PB28, PB29, PB30) -------------------

    def estimar_custo_evento(self):
        print("\n--- Estimativa de Custo de Produção ---")
        codigo = entrada.ler_texto_obrigatorio("Informe o código do evento: ")
        try:
            self._sistema.estimar_custo_evento(codigo)
        except ValueError:
            print(f"Evento com código '{codigo.strip().upper()}' não encontrado.")
            return

        evento = self._sistema.buscar_evento_por_codigo(codigo)
        print(f"\nEvento: {evento.titulo} ({evento.categoria})")
        print(f"Custo estimado de produção: {evento.get_custo_formatado()}")
