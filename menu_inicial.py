import entrada
from interface_administrador import InterfaceAdministrador
from interface_participante import InterfaceParticipante


class MenuInicial:
    """Tela principal do UML: escolha de perfil e encerramento de sessão (HU-A04)."""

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
            InterfaceAdministrador(self._sistema).exibir_menu_gestao()
            self.encerrar_sessao("Administrador")
        elif opcao == "2":
            self._identificar_participante()
        elif opcao == "0":
            self._executando = False
            print("\nAplicação encerrada. Até logo!")
        else:
            print("Opção inválida. Informe 1, 2 ou 0.")

    def _identificar_participante(self):
        print("\n--- Identificação do Participante ---")
        codigo = entrada.ler_texto_obrigatorio("Informe seu código de participante: ")
        participante = self._sistema.buscar_participante_por_codigo(codigo)

        if participante is None:
            # PB36: o participante precisa ter sido cadastrado pelo administrador (PB13)
            print(
                f"Código '{codigo.strip().upper()}' não encontrado. "
                "Procure o administrador para realizar o seu cadastro."
            )
            return

        print(f"Bem-vindo(a), {participante.nome} [{participante.codigo}]!")
        InterfaceParticipante(self._sistema, participante.codigo).exibir_menu_participante()
        self.encerrar_sessao("Participante")

    def encerrar_sessao(self, perfil_nome):
        print(f"\nSessão do perfil {perfil_nome} encerrada. Retornando à escolha de perfil...")
