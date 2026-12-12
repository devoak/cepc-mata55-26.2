import entrada
from evento import ApresentacaoOnline


class InterfaceParticipante:
    """«boundary» do UML: funções disponíveis ao participante identificado pelo código."""

    def __init__(self, sistema, cod_participante):
        self._sistema = sistema
        self._cod_participante = cod_participante

    @property
    def cod_participante(self):
        return self._cod_participante

    def exibir_menu_participante(self):
        while True:
            print(f"\n=== MENU DO PARTICIPANTE ({self._cod_participante}) ===")
            print("1 - Consultar programação de eventos")
            print("2 - Visualizar detalhes de um evento e vagas disponíveis")
            print("3 - Realizar inscrição em um evento")
            print("4 - Consultar minhas inscrições")
            print("5 - Cancelar uma inscrição minha")
            print("6 - Obter link de transmissão")
            print("0 - Encerrar sessão e trocar de perfil")

            opcao = input("Escolha uma opção: ").strip()

            if opcao == "1":
                self.consultar_eventos_disponiveis()
            elif opcao == "2":
                self.consultar_detalhes_evento()
            elif opcao == "3":
                self.realizar_inscricao()
            elif opcao == "4":
                self.consultar_minhas_inscricoes()
            elif opcao == "5":
                self.cancelar_propria_inscricao()
            elif opcao == "6":
                self.obter_link_transmissao()
            elif opcao == "0":
                return
            else:
                print("Opção inválida. Tente novamente.")

    def consultar_eventos_disponiveis(self):
        print("\n--- Programação Cultural do CEPC (Ordem de Data) ---")
        eventos = self._sistema.consultar_eventos()
        if not eventos:
            print("Ainda não há eventos disponíveis na programação.")
            return
        for evento in eventos:
            print(f"- {evento} | Vagas disponíveis: {evento.vagas_disponiveis}")

    def consultar_detalhes_evento(self):
        print("\n--- Detalhes do Evento e Disponibilidade de Vagas ---")
        codigo = entrada.ler_texto_obrigatorio("Informe o código do evento: ")
        evento = self._sistema.buscar_evento_por_codigo(codigo)
        if evento is None:
            print(f"Evento com código '{codigo.strip().upper()}' não encontrado.")
            return

        detalhes = evento.get_detalhes()
        if evento.verificar_disponibilidade():
            detalhes += "\nSituação das vagas: Disponível (há vagas)"
        else:
            detalhes += "\nSituação das vagas: Indisponível (sem vagas no momento)"
        # RN05: o link não é exposto na consulta pública
        if isinstance(evento, ApresentacaoOnline):
            detalhes += "\nAcesso à transmissão: link restrito a participantes inscritos"
        print("\n" + detalhes)

    def realizar_inscricao(self):
        print("\n--- Inscrição em Evento ---")
        cod_evento = entrada.ler_texto_obrigatorio("Informe o código do evento: ")
        try:
            inscricao = self._sistema.realizar_inscricao(self._cod_participante, cod_evento)
        except ValueError as erro:
            print(f"Inscrição não realizada: {erro}")
            return

        data_formatada = inscricao.data_inscricao.strftime("%d/%m/%Y")
        print("\nInscrição realizada com sucesso!")
        print(f"Código da inscrição: {inscricao.codigo}")
        print(f"Data da inscrição: {data_formatada}")
        print(f"Evento: {inscricao.evento.titulo}")
        print(f"Vagas restantes: {inscricao.evento.vagas_disponiveis}")

    def consultar_minhas_inscricoes(self):
        print("\n--- Minhas Inscrições ---")
        inscricoes = self._sistema.consultar_inscricoes_participante(self._cod_participante)
        if not inscricoes:
            print("Você ainda não possui inscrições.")
            return
        for inscricao in inscricoes:
            data_formatada = inscricao.data_inscricao.strftime("%d/%m/%Y")
            print(
                f"- [{inscricao.codigo}] {inscricao.evento.titulo} ({inscricao.evento.codigo}) "
                f"| Inscrito em: {data_formatada} | Status: {inscricao.status.value}"
            )

    def cancelar_propria_inscricao(self):
        print("\n--- Cancelamento de Inscrição ---")
        codigo = entrada.ler_texto_obrigatorio("Informe o código da inscrição que deseja cancelar: ")
        try:
            inscricao = self._sistema.cancelar_inscricao_propria(self._cod_participante, codigo)
        except ValueError as erro:
            print(f"Não foi possível cancelar: {erro}")
            return
        print(f"\nInscrição {inscricao.codigo} cancelada com sucesso.")
        print(f"Evento: {inscricao.evento.titulo} | Vagas disponíveis: {inscricao.evento.vagas_disponiveis}")

    def obter_link_transmissao(self):
        print("\n--- Link de Transmissão ---")
        cod_evento = entrada.ler_texto_obrigatorio("Informe o código da apresentação musical: ")
        try:
            link = self._sistema.obter_link_transmissao(self._cod_participante, cod_evento)
        except ValueError as erro:
            print(f"Não foi possível obter o link: {erro}")
            return
        print(f"\nLink de transmissão: {link}")
