from menu import Menu
from participante import Participante
from sistema import SistemaCEPC


def main():
    sistema = SistemaCEPC()

    # Participante inicial apenas para demonstrar reconhecimento no PB36
    sistema.cadastrar_participante(
        Participante("P001", "Maria Silva", "maria@email.com", "(71) 99999-0001")
    )

    menu = Menu(sistema)
    menu.iniciar_aplicacao()


if __name__ == "__main__":
    main()
