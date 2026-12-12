# CEPC – Sistema de Gerenciamento de Eventos Culturais

Trabalho final de **MATA55 – Programação Orientada a Objetos**, do Departamento de Ciência da Computação da Universidade Federal da Bahia (UFBA).
Professora: Rita Suzana P. Maciel.

## Sobre o projeto

O Centro de Eventos e Produções Culturais (CEPC) organiza exposições, apresentações musicais e oficinas. Esta aplicação, escrita em Python, apoia a organização desses eventos, o controle de inscrições e o acompanhamento das vagas. O desenvolvimento foi organizado em Sprints, com base em Scrum.

## Funcionalidades

**Administrador de eventos**
- Cadastra eventos e participantes.
- Consulta a programação, os detalhes dos eventos, os participantes e os inscritos.
- Cancela inscrições.
- Estima o custo de produção de um evento.

**Participante** (identificado pelo código, sem senha)
- Consulta a programação e as vagas disponíveis.
- Inscreve-se em eventos.
- Consulta e cancela as próprias inscrições.
- Obtém o link de transmissão, se tiver inscrição ativa no evento.

**Sistemas externos**
- Consultam, somente para leitura, os dados básicos e as vagas de um evento.

## Como executar

É necessário ter o Python 3.8 ou superior. A aplicação e os testes usam apenas a biblioteca padrão.

```bash
python main.py                  # inicia a aplicação
python main.py --demo           # inicia com o participante de demonstração P001
python main.py --api            # ativa também as consultas externas
python executar_testes.py       # executa os casos de teste
python demo_consulta_externa.py # demonstra a consulta externa
```

Com `--api`, e enquanto a aplicação estiver aberta, as consultas ficam disponíveis apenas no próprio computador:

```text
GET http://127.0.0.1:8000/eventos/{codigo}
GET http://127.0.0.1:8000/eventos/{codigo}/vagas
```

Os dados são mantidos em memória e se perdem quando a aplicação é encerrada.

## Principais regras de negócio

- Códigos de eventos, participantes e inscrições são únicos.
- Somente inscrições ativas ocupam vagas.
- Um participante não pode ter duas inscrições ativas no mesmo evento.
- Cancelar uma inscrição libera a vaga e mantém o registro.
- O participante só acessa o link de transmissão com inscrição ativa.

| Categoria | Custo estimado de produção |
|---|---|
| Exposição | R$ 500,00 por sala + R$ 100,00 por obra |
| Apresentação musical | R$ 800,00 por artista |
| Oficina | R$ 120,00 por hora de atividade prática |

## Organização do código

| Arquivo | Responsabilidade |
|---|---|
| `main.py` | Ponto de entrada |
| `evento.py`, `participante.py`, `inscricao.py` | Classes do domínio |
| `sistema.py` | Armazenamento e regras de negócio |
| `menu_inicial.py`, `interface_*.py`, `entrada.py` | Interface de texto e validação de entradas |
| `consulta_externa.py`, `api_externa.py` | Consultas de sistemas externos |
| `testes_*.py`, `executar_testes.py` | Casos de teste |
| `uml/` | Diagramas UML e o script que os gera |

O projeto aplica encapsulamento, herança, polimorfismo, classes abstratas e sobrecarga de operadores.

## Documentação

- [Documentação final](Documentacao_Final_CEPC.pdf)
- [Diagramas UML](uml/UML_final_CEPC.pdf)
- [Product Backlog](PRODUCT_BACKLOG.md)
- [Registro dos Sprints](REGISTRO_SPRINTS.md)
- [Ambiente colaborativo](AMBIENTE_COLABORATIVO.md)
- [Roteiro de demonstração](ROTEIRO_DEMONSTRACAO.md)

## Equipe

| Nome | Papel |
|---|---|
| [preencher] | Scrum Master |
| [preencher] | Product Owner |
| [preencher] | Desenvolvimento |
| [preencher] | Desenvolvimento |