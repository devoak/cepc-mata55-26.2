# CEPC - Sistema de Gerenciamento de Eventos Culturais (Sprint 2)

Implementação do **Sprint 2 – Eventos e consulta da programação** para a disciplina MATA55 (Programação Orientada a Objetos em Python - UFBA), cobrindo os itens **PB04 a PB12**, **PB33**, **PB36** e **PB37**, bem como as histórias de usuário **HU-A01 a HU-A06**.

## Estrutura dos Arquivos

- `evento.py`: Classe abstrata `Evento` e subclasses `Exposicao`, `ApresentacaoMusical`, `ApresentacaoOnline` e `Oficina`.
- `participante.py`: Classe `Participante` para representação e identificação por código.
- `sistema.py`: Classe `SistemaCEPC` com armazenamento em memória, verificação de unicidade de código e consulta ordenada por data.
- `perfis.py`: Interfaces e implementações dos perfis `Adm` e `AcessoParticipante`.
- `menu.py`: Interface de linha de comando com fluxos separados para Administrador e Participante e validação de entradas.
- `main.py`: Ponto de entrada executável da aplicação.

## Como Executar

A partir desta pasta, execute:

```bash
python main.py
```

Não é necessária nenhuma biblioteca externa (utiliza apenas módulos padrão do Python: `abc` e `datetime`).
