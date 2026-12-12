"""Executa todos os casos de teste do projeto (PB38). Execute: python executar_testes.py"""
import importlib

MODULOS = ["testes_sprint2", "testes_sprint3", "testes_sprint4", "testes_sprint5", "testes_sprint6", "testes_historias"]

total = 0
for nome_modulo in MODULOS:
    modulo = importlib.import_module(nome_modulo)
    for nome, funcao in vars(modulo).items():
        if nome.startswith("teste_") and callable(funcao):
            funcao()
            total += 1
            print(f"OK  {nome_modulo}.{nome}")
print(f"\n{total} testes passaram.")
