from datetime import datetime
from evento import (
    ApresentacaoMusical,
    ApresentacaoOnline,
    Exposicao,
    Oficina,
)
from participante import Participante
from perfis import AcessoParticipante, Adm


class Menu:
    def __init__(self, sistema):
        self._sistema = sistema
        self._executando = True

    def iniciar_aplicacao(self):
        print("=" * 55)
        print("  SISTEMA DE GERENCIAMENTO DE EVENTOS CULTURAIS - CEPC")
        print("=" * 55)
        while self._executando:
            self.escolher_perfil()

    def escolher_perfil(self):
        print("\n--- ESCOLHA DE PERFIL ---")
        print("1 - Administrador de Eventos")
        print("2 - Participante")
        print("0 - Sair da aplicação")

        opcao = input("Selecione uma opção: ").strip()

        if opcao == "1":
            adm = Adm("ADM01", "Administrador CEPC", self._sistema)
            self._fluxo_administrador(adm)
        elif opcao == "2":
            self._iniciar_sessao_participante()
        elif opcao == "0":
            self._executando = False
            print("\nAplicação encerrada. Até logo!")
        else:
            print("Opção inválida. Informe 1, 2 ou 0.")

    def encerrar_sessao(self, perfil_nome):
        print(f"\nSessão do perfil {perfil_nome} encerrada. Retornando à escolha de perfil...")

    # ------------------- FLUXO DO ADMINISTRADOR -------------------

    def _fluxo_administrador(self, adm):
        print(f"\nAcesso concedido: {adm.nome}")
        while True:
            print("\n=== MENU DO ADMINISTRADOR ===")
            print("1 - Cadastrar Exposição")
            print("2 - Cadastrar Apresentação Musical")
            print("3 - Cadastrar Oficina")
            print("4 - Consultar programação de eventos")
            print("5 - Consultar detalhes de um evento")
            print("0 - Encerrar sessão e trocar de perfil")

            opcao = input("Escolha uma opção: ").strip()

            if opcao == "1":
                self._cadastrar_exposicao(adm)
            elif opcao == "2":
                self._cadastrar_apresentacao_musical(adm)
            elif opcao == "3":
                self._cadastrar_oficina(adm)
            elif opcao == "4":
                self._consultar_programacao_adm(adm)
            elif opcao == "5":
                self._consultar_detalhes_adm(adm)
            elif opcao == "0":
                self.encerrar_sessao("Administrador")
                break
            else:
                print("Opção inválida. Tente novamente.")

    def _ler_dados_gerais_evento(self):
        codigo = self._ler_texto_obrigatorio("Código do evento: ")
        titulo = self._ler_texto_obrigatorio("Título do evento: ")
        data_realizacao = self._ler_data("Data de realização (DD/MM/AAAA): ")
        duracao = self._ler_inteiro_nao_negativo(
            "Duração em minutos [Enter para 0]: ", opcional=True
        )
        capacidade = self._ler_inteiro_nao_negativo(
            "Capacidade máxima [Enter para 0]: ", opcional=True
        )
        return codigo, titulo, data_realizacao, duracao, capacidade

    def _cadastrar_exposicao(self, adm):
        print("\n--- Cadastro de Exposição ---")
        try:
            codigo, titulo, data_realizacao, duracao, capacidade = self._ler_dados_gerais_evento()
            qtd_salas = self._ler_inteiro_nao_negativo("Quantidade de salas utilizadas: ")
            qtd_obras = self._ler_inteiro_nao_negativo("Quantidade de obras expostas: ")

            evento = Exposicao(
                codigo=codigo,
                titulo=titulo,
                data_realizacao=data_realizacao,
                qtd_salas=qtd_salas,
                qtd_obras=qtd_obras,
                duracao=duracao,
                capacidade_maxima=capacidade,
            )
            self._finalizar_cadastro_evento(adm, evento)
        except ValueError as erro:
            print(f"Não foi possível concluir o cadastro: {erro}")

    def _cadastrar_apresentacao_musical(self, adm):
        print("\n--- Cadastro de Apresentação Musical ---")
        try:
            codigo, titulo, data_realizacao, duracao, capacidade = self._ler_dados_gerais_evento()
            estilo = self._ler_texto_obrigatorio("Estilo musical: ")
            qtd_artistas = self._ler_inteiro_nao_negativo("Quantidade de artistas participantes: ")
            havera_transmissao = self._ler_sim_nao("Haverá transmissão on-line? (S/N): ")

            if havera_transmissao:
                url = self._ler_texto_obrigatorio("Endereço eletrônico (URL) da transmissão: ")
                evento = ApresentacaoOnline(
                    codigo=codigo,
                    titulo=titulo,
                    data_realizacao=data_realizacao,
                    estilo_musical=estilo,
                    qtd_artistas=qtd_artistas,
                    url_transmissao=url,
                    duracao=duracao,
                    capacidade_maxima=capacidade,
                )
            else:
                evento = ApresentacaoMusical(
                    codigo=codigo,
                    titulo=titulo,
                    data_realizacao=data_realizacao,
                    estilo_musical=estilo,
                    qtd_artistas=qtd_artistas,
                    duracao=duracao,
                    capacidade_maxima=capacidade,
                    transmissao_online=False,
                )

            self._finalizar_cadastro_evento(adm, evento)
        except ValueError as erro:
            print(f"Não foi possível concluir o cadastro: {erro}")

    def _cadastrar_oficina(self, adm):
        print("\n--- Cadastro de Oficina ---")
        try:
            codigo, titulo, data_realizacao, duracao, capacidade = self._ler_dados_gerais_evento()
            tema = self._ler_texto_obrigatorio("Tema da oficina: ")
            instrutor = self._ler_texto_obrigatorio("Nome do instrutor responsável: ")
            horas_praticas = self._ler_inteiro_nao_negativo("Quantidade de horas práticas: ")

            evento = Oficina(
                codigo=codigo,
                titulo=titulo,
                data_realizacao=data_realizacao,
                tema=tema,
                instrutor=instrutor,
                horas_praticas=horas_praticas,
                duracao=duracao,
                capacidade_maxima=capacidade,
            )
            self._finalizar_cadastro_evento(adm, evento)
        except ValueError as erro:
            print(f"Não foi possível concluir o cadastro: {erro}")

    def _finalizar_cadastro_evento(self, adm, evento):
        if adm.cadastrar_evento(evento):
            print(f"\nCadastro realizado com sucesso: {evento}")
        else:
            print(
                f"\nCadastro recusado: o código '{evento.codigo}' já está em uso por outro evento."
            )

    def _consultar_programacao_adm(self, adm):
        print("\n--- Programação de Eventos Cadastrados (Ordem de Data) ---")
        eventos = adm.consultar_eventos()
        if not eventos:
            print("Nenhum evento cadastrado no momento.")
            return

        for evento in eventos:
            print(f"- {evento}")

    def _consultar_detalhes_adm(self, adm):
        print("\n--- Consultar Detalhes do Evento (Administrador) ---")
        codigo = self._ler_texto_obrigatorio("Informe o código do evento: ")
        detalhes = adm.consultar_dados_evento(codigo)
        if detalhes is None:
            print(f"Evento com código '{codigo.strip().upper()}' não encontrado.")
        else:
            print("\n" + detalhes)

    # ------------------- FLUXO DO PARTICIPANTE -------------------

    def _iniciar_sessao_participante(self):
        print("\n--- Identificação do Participante ---")
        codigo = self._ler_texto_obrigatorio("Informe seu código de participante: ")
        participante = self._sistema.buscar_participante_por_codigo(codigo)

        if participante is None:
            # No Sprint 2, o cadastro formal de participantes (PB13) ainda será entregue no Sprint 3.
            # Por isso, permite o acesso de consulta identificando o participante pelo código (PB36).
            participante = Participante(codigo=codigo)
            print(f"Participante identificado pelo código [{participante.codigo}].")
        else:
            print(f"Bem-vindo(a), {participante.nome} [{participante.codigo}]!")

        perfil_participante = AcessoParticipante(participante, self._sistema)
        self._fluxo_participante(perfil_participante)

    def _fluxo_participante(self, perfil_participante):
        while True:
            print(f"\n=== MENU DO PARTICIPANTE ({perfil_participante.codigo}) ===")
            print("1 - Consultar programação de eventos")
            print("2 - Visualizar detalhes de um evento e vagas disponíveis")
            print("0 - Encerrar sessão e trocar de perfil")

            opcao = input("Escolha uma opção: ").strip()

            if opcao == "1":
                self._consultar_programacao_participante(perfil_participante)
            elif opcao == "2":
                self._consultar_detalhes_participante(perfil_participante)
            elif opcao == "0":
                self.encerrar_sessao("Participante")
                break
            else:
                print("Opção inválida. Tente novamente.")

    def _consultar_programacao_participante(self, perfil_participante):
        print("\n--- Programação Cultural do CEPC (Ordem de Data) ---")
        eventos = perfil_participante.consultar_programacao()
        if not eventos:
            print("Ainda não há eventos disponíveis na programação.")
            return

        for evento in eventos:
            print(f"- {evento} | Vagas disponíveis: {evento.vagas_disponiveis}")

    def _consultar_detalhes_participante(self, perfil_participante):
        print("\n--- Detalhes do Evento e Disponibilidade de Vagas ---")
        codigo = self._ler_texto_obrigatorio("Informe o código do evento: ")
        detalhes = perfil_participante.consultar_dados_evento(codigo)
        if detalhes is None:
            print(f"Evento com código '{codigo.strip().upper()}' não encontrado.")
        else:
            print("\n" + detalhes)

    # ------------------- VALIDAÇÃO DE ENTRADAS (PB33) -------------------

    def _ler_texto_obrigatorio(self, mensagem):
        while True:
            texto = input(mensagem).strip()
            if texto:
                return texto
            print("Entrada inválida: este campo é obrigatório e não pode ficar vazio.")

    def _ler_data(self, mensagem):
        while True:
            texto = input(mensagem).strip()
            try:
                return datetime.strptime(texto, "%d/%m/%Y").date()
            except ValueError:
                print("Data inválida. Utilize o formato DD/MM/AAAA (ex.: 25/05/2026).")

    def _ler_inteiro_nao_negativo(self, mensagem, opcional=False):
        while True:
            texto = input(mensagem).strip()
            if opcional and texto == "":
                return 0
            try:
                valor = int(texto)
                if valor < 0:
                    print("Valor inválido: não são aceitos números negativos.")
                else:
                    return valor
            except ValueError:
                print("Valor inválido: informe um número inteiro válido.")

    def _ler_sim_nao(self, mensagem):
        while True:
            resposta = input(mensagem).strip().upper()
            if resposta in ("S", "SIM"):
                return True
            if resposta in ("N", "NAO", "NÃO"):
                return False
            print("Resposta inválida. Digite S para Sim ou N para Não.")
