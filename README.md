# CEPC - Sistema de Gerenciamento de Eventos Culturais (versão final - Sprint 6)

Trabalho final de MATA55 - Programação Orientada a Objetos (UFBA), em Python, desenvolvido com Scrum.
Aplicação de console, em memória, sem bibliotecas externas (somente `abc`, `datetime` e `enum`).

## Como executar

```bash
python main.py                   # aplicação (menu de perfis)
python executar_testes.py        # todos os testes (15 casos)
python demo_consulta_externa.py  # demonstração das consultas externas (PB31 e PB32)
```

Requer Python 3.8 ou superior. Participante de demonstração já cadastrado: código `P001`.

## Como usar

1. Ao iniciar, escolha o perfil: **1 - Administrador** ou **2 - Participante**.
2. **Administrador:** cadastra eventos (exposição, apresentação musical, oficina) e participantes, consulta programação,
   detalhes, participantes e inscrições de um evento, cancela inscrições e estima o custo de produção.
3. **Participante:** identifica-se pelo código (precisa estar cadastrado pelo administrador), consulta a programação e as vagas,
   inscreve-se, consulta e cancela as próprias inscrições e obtém o link de transmissão (somente com inscrição ativa).
4. Em ambos, a opção **0** encerra a sessão e volta à escolha de perfil.

Um roteiro de apresentação está em `ROTEIRO_DEMONSTRACAO.md`.

## Estrutura dos arquivos

| Arquivo | Conteúdo |
|---|---|
| `evento.py` | `Evento` (abstrata), `Exposicao`, `ApresentacaoMusical`, `ApresentacaoOnline`, `Oficina` |
| `participante.py` | `Participante` (dados obrigatórios, e-mail validado) |
| `inscricao.py` | `StatusInscricao` (enum) e `Inscricao` |
| `sistema.py` | `SistemaCEPC`: armazenamento em memória e regras de negócio |
| `consulta_externa.py` | `ConsultaExterna`: consultas somente de leitura para sistemas externos |
| `menu_inicial.py`, `interface_administrador.py`, `interface_participante.py`, `entrada.py` | Interface de console e validação de entradas |
| `testes_sprint3.py` a `testes_sprint6.py`, `executar_testes.py` | Casos de teste |
| `INCONSISTENCIAS_UML.md` | Divergências do UML e decisões tomadas |
| `REGISTRO_SPRINTS.md` | Registro dos Sprints (rascunho para a equipe revisar) |

## Conceitos de POO aplicados

- **Encapsulamento**: atributos privados (`_nome`) com `@property` e validação nos setters; listas internas expostas só por cópia.
- **Herança**: `Exposicao`, `ApresentacaoMusical` e `Oficina` herdam de `Evento`; `ApresentacaoOnline` herda de `ApresentacaoMusical`.
- **Polimorfismo**: cada categoria sobrescreve `calcular_custo_producao()` e `get_detalhes()`.
- **Composição**: `Evento` e `Participante` guardam suas `Inscricao`; `Inscricao` referencia participante e evento;
  `SistemaCEPC` mantém as coleções; as interfaces e `ConsultaExterna` guardam o sistema.
- **Sobrecarga de operadores**: `__eq__` (unicidade por código), `__lt__` (ordenação) e `__str__` em `Evento`, `Participante` e `Inscricao`.

## Rastreabilidade: Product Backlog e regras de negócio

| Item | Onde está |
|---|---|
| PB04, PB36, HU-A04 | `menu_inicial.py` (perfis separados, identificação por código, encerrar sessão) |
| PB05 a PB07, PB08 | `Interface*Administrador.cadastrar_*`, `SistemaCEPC.cadastrar_evento`, `validar_codigo_unico` |
| PB09 a PB12 | `consultar_programacao`, `consultar_detalhes_evento` (administrador e participante) |
| PB13 a PB15 | `Participante`, `SistemaCEPC.cadastrar_participante`, `consultar_participantes` |
| PB16 a PB20 | `SistemaCEPC.realizar_inscricao`, `Inscricao` (código sequencial e data automáticos) |
| PB21 a PB25 | `consultar_inscricoes_*`, `cancelar_inscricao`, `cancelar_inscricao_propria`, `Evento.vagas_disponiveis` |
| PB26, PB27 | `SistemaCEPC.obter_link_transmissao` |
| PB28 a PB30 | `calcular_custo_producao()` em cada categoria, `estimar_custo_evento` |
| PB31, PB32 | `ConsultaExterna` |
| PB33 | setters das classes de domínio e `entrada.py` (mensagens claras em todos os fluxos) |
| PB37 | armazenamento em memória (dicionários em `SistemaCEPC`) |
| PB38 | `executar_testes.py` |

| Regra | Onde |
|---|---|
| RN01 | `validar_codigo_unico` (eventos, participantes, inscrições) |
| RN02 | `realizar_inscricao` + `Evento.verificar_disponibilidade` |
| RN03 | `Evento.possui_inscricao_ativa` |
| RN04, RN08 | `Evento.vagas_disponiveis` conta só inscrições ativas |
| RN05 | `obter_link_transmissao`; link nunca aparece na consulta do participante nem na externa |
| RN06, RN07 | hierarquia de `Evento`; só `ApresentacaoOnline` tem URL |
| RN09 | validações dos setters e de `entrada.py` |

## Limitações conhecidas

- Os dados ficam em memória e se perdem ao encerrar (PB37 permite essa escolha).
- A consulta externa é uma classe Python (`ConsultaExterna`), sem servidor de rede; não faz parte do menu para manter só os dois perfis (HU-A04).
- Leitura adotada para a RN03: só inscrição **ativa** bloqueia nova inscrição (texto do enunciado truncado; confirmar com a professora).
