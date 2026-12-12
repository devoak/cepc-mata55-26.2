# CEPC - Sistema de Gerenciamento de Eventos Culturais (Sprint 5)

Implementação até o **Sprint 5 – Custos de produção** (MATA55 - POO em Python - UFBA).

Cobre: **PB04 a PB30**, **PB33**, **PB36** e **PB37**; histórias **HU-A01 a HU-A10**.
Fica para o Sprint 6: consultas externas somente de leitura (PB31, PB32) e documentação final.
As divergências do UML em relação aos documentos estão em `INCONSISTENCIAS_UML.md`.

## Estrutura dos Arquivos (alinhada ao diagrama UML)

- `evento.py`: `Evento` (abstrata), `Exposicao`, `ApresentacaoMusical`, `ApresentacaoOnline`, `Oficina`.
- `participante.py`: `Participante` com dados obrigatórios e validação de e-mail (PB13).
- `inscricao.py`: `StatusInscricao` (enum ATIVA/CANCELADA) e `Inscricao` (código e data gerados pela aplicação).
- `sistema.py`: `SistemaCEPC` com dicionários por código, `validar_codigo_unico`, `validar_email` e `realizar_inscricao`.
- `menu_inicial.py`: `MenuInicial` (escolha de perfil, identificação do participante, encerrar sessão).
- `interface_administrador.py`: `InterfaceAdministrador` («boundary» do administrador).
- `interface_participante.py`: `InterfaceParticipante` («boundary» do participante).
- `entrada.py`: leitura e validação de entradas (PB33).
- `main.py`: ponto de entrada. `testes_sprint3.py`, `testes_sprint4.py` e `testes_sprint5.py`: casos de teste (PB38).
- `INCONSISTENCIAS_UML.md`: inconsistências do UML e decisões tomadas.

## Conceitos de POO aplicados

- **Encapsulamento**: atributos privados (`_nome`) com `@property` e validação nos setters.
- **Polimorfismo/herança nos custos**: cada categoria sobrescreve `calcular_custo_producao()` com sua regra (R$ 500/sala + R$ 100/obra; R$ 800/artista; R$ 120/hora prática).
- **Herança**: `Exposicao`, `ApresentacaoMusical` e `Oficina` herdam de `Evento`; `ApresentacaoOnline` herda de `ApresentacaoMusical`.
- **Composição**: `Evento` e `Participante` guardam suas `Inscricao`; `SistemaCEPC` mantém as coleções; `Inscricao` referencia um participante e um evento.
- **Sobrecarga**: `__eq__` (unicidade por código), `__lt__` (ordenação) e `__str__` em `Evento`, `Participante` e `Inscricao`.

## Como Executar

```bash
python main.py              # aplicação
python testes_sprint3.py    # testes do Sprint 3
python testes_sprint4.py    # testes do Sprint 4
python testes_sprint5.py    # testes do Sprint 5
```

Participante de demonstração: código `P001`. Somente módulos padrão (`abc`, `datetime`).
