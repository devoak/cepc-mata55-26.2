"""Ponto de entrada do CEPC.

python main.py           aplicação sem dados pré-cadastrados
python main.py --demo    cadastra o participante de demonstração P001
python main.py --api     também publica as consultas externas em http://127.0.0.1:8000
"""
import sys

from api_externa import ServidorConsultaExterna
from menu_inicial import MenuInicial
from participante import Participante
from sistema import SistemaCEPC


def criar_sistema(demo=False):
    sistema = SistemaCEPC()
    if demo:
        sistema.cadastrar_participante(
            Participante("P001", "Maria Silva", "maria@email.com", "(71) 99999-0001")
        )
    return sistema


def main(argumentos=None):
    argumentos = sys.argv[1:] if argumentos is None else argumentos
    sistema = criar_sistema(demo="--demo" in argumentos)
    servidor = None
    if "--api" in argumentos:
        try:
            servidor = ServidorConsultaExterna(sistema)
            servidor.iniciar()
            print(f"Consultas externas (somente leitura) em {servidor.endereco}")
        except OSError as erro:
            servidor = None
            print(f"Não foi possível iniciar as consultas externas: {erro}")
    try:
        MenuInicial(sistema).iniciar_aplicacao()
    except (KeyboardInterrupt, EOFError):
        print("\n\nAplicação encerrada. Até logo!")
    finally:
        if servidor is not None:
            servidor.parar()


if __name__ == "__main__":
    main()
