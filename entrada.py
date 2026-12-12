"""Funções de leitura e validação de entradas do usuário (PB33), usadas pelas interfaces."""
from datetime import datetime


def ler_texto_obrigatorio(mensagem):
    while True:
        texto = input(mensagem).strip()
        if texto:
            return texto
        print("Entrada inválida: este campo é obrigatório e não pode ficar vazio.")


def ler_data(mensagem):
    while True:
        texto = input(mensagem).strip()
        try:
            return datetime.strptime(texto, "%d/%m/%Y").date()
        except ValueError:
            print("Data inválida. Utilize o formato DD/MM/AAAA (ex.: 25/05/2026).")


def ler_inteiro_nao_negativo(mensagem, opcional=False):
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


def ler_sim_nao(mensagem):
    while True:
        resposta = input(mensagem).strip().upper()
        if resposta in ("S", "SIM"):
            return True
        if resposta in ("N", "NAO", "NÃO"):
            return False
        print("Resposta inválida. Digite S para Sim ou N para Não.")


def ler_url(mensagem, validador):
    """Repete até receber um endereço eletrônico válido (HU-A02, RN07)."""
    while True:
        texto = input(mensagem).strip()
        if validador(texto):
            return texto
        print("Endereço inválido. Informe uma URL iniciada por http:// ou https://.")


def ler_email(mensagem, validador):
    """Lê um e-mail e repete até que `validador(email)` aceite o formato."""
    while True:
        texto = input(mensagem).strip()
        if not texto:
            print("Entrada inválida: este campo é obrigatório e não pode ficar vazio.")
        elif not validador(texto):
            print("E-mail inválido. Utilize o formato nome@dominio.com.")
        else:
            return texto
