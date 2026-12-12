"""Demonstração de um sistema externo consultando o CEPC (PB31 e PB32). Execute: python demo_consulta_externa.py"""
from datetime import date

from consulta_externa import ConsultaExterna
from evento import ApresentacaoOnline, Oficina
from participante import Participante
from sistema import SistemaCEPC

sistema = SistemaCEPC()
sistema.cadastrar_evento(Oficina("O1", "Oficina de Cerâmica", date(2026, 5, 10), "Cerâmica", "Ana", 4, 120, 1))
sistema.cadastrar_evento(
    ApresentacaoOnline("M1", "Show de Jazz", date(2026, 6, 1), "Jazz", 4, "https://x.com/live", 90, 50)
)
sistema.cadastrar_participante(Participante("P1", "Ana", "ana@x.com", "71"))

externo = ConsultaExterna(sistema)
for codigo in ("O1", "M1"):
    print("Dados básicos:", externo.consultar_dados_basicos_evento(codigo))
    print("Vagas:", externo.consultar_quantidade_vagas(codigo), "| Existe vaga:", externo.existe_vaga(codigo))

sistema.realizar_inscricao("P1", "O1")  # lota a oficina (capacidade 1)
print("Após uma inscrição em O1 -> vagas:", externo.consultar_quantidade_vagas("O1"),
      "| existe vaga:", externo.existe_vaga("O1"))
try:
    externo.consultar_quantidade_vagas("XX")
except ValueError as erro:
    print("Evento inexistente:", erro)
