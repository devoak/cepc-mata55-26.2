from menu_inicial import MenuInicial
from participante import Participante
from sistema import SistemaCEPC


def main():
    sistema = SistemaCEPC()

    # Participante inicial de demonstração (identificação pelo código - PB36)
    sistema.cadastrar_participante(
        Participante("P001", "Maria Silva", "maria@email.com", "(71) 99999-0001")
    )

    menu = MenuInicial(sistema)
    menu.iniciar_aplicacao()


if __name__ == "__main__":
    main()
