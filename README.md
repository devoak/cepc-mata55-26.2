# CEPC - Sistema de Gerenciamento de Eventos Culturais

MATA55, UFBA. Python 3.8+, console, dados em memória, somente biblioteca padrão.

## Como executar

```bash
python main.py              # aplicação, sem dados iniciais
python main.py --demo       # cria o participante P001
python main.py --api        # publica consultas externas em http://127.0.0.1:8000
python executar_testes.py   # casos de teste
python demo_consulta_externa.py
python uml/gerar_uml.py     # regenera a UML (Graphviz e pypdf)
```

Consultas externas (com --api): GET /eventos/{codigo} e GET /eventos/{codigo}/vagas.

Documentação completa: Documentacao_Final_CEPC.pdf. UML: uml/UML_final_CEPC.pdf.
