# Inconsistências do UML e decisões tomadas no código

O UML foi um desenho inicial e **não será mais editado**. Onde ele diverge do enunciado, do
Product Backlog ou das Histórias de Usuário, o código segue os documentos do professor.

| # | Inconsistência no UML | Referência | Decisão no código | Situação |
|---|---|---|---|---|
| 1 | `confirmarInscricao()` em `Inscricao` e `SistemaCEPC`, sem estado "pendente" no enum. | Enunciado 3.2: a inscrição é gerada na hora e está ativa ou cancelada | Não implementado. A inscrição nasce `ATIVA`. | Resolvido |
| 2 | `removerInscricao()` em `Evento` e `Participante`. | HU-A10: o registro cancelado é mantido com status "cancelada" | Removido. O cancelamento é `Inscricao.cancelar()`, só muda o status. | Resolvido |
| 3 | `verificarDisponibilidade(): int`. | Nome e uso indicam um teste verdadeiro/falso | Retorna `bool`; a quantidade está em `vagas_disponiveis`. | Resolvido |
| 4 | `vagasDisponiveis` como atributo guardado. | HU-A09: inscrições ativas + vagas = capacidade | É propriedade calculada a partir das inscrições ativas (RN04/RN08), logo não dessincroniza. | Resolvido |
| 5 | `transmissaoOnline: bool` junto com a subclasse `ApresentacaoOnline`. | RN07: só apresentação com transmissão tem endereço | `transmissao_online` é derivado da classe: `False` em `ApresentacaoMusical`, `True` em `ApresentacaoOnline`. | Resolvido |
| 6 | `InterfaceParticipante` sem "visualizar detalhes e vagas"; `consultarEventosDisponiveis` sugere filtrar só eventos com vaga. | PB11, PB12, item 3.4 | Há a opção de detalhes. A programação lista todos os eventos com a quantidade de vagas. | Resolvido |
| 7 | `SistemaCEPC` sem consultas de inscrições por evento e por participante, e sem link protegido. | PB21, PB23, PB26, PB27, HU-A09, RN05 | `consultar_inscricoes_evento`, `consultar_inscricoes_participante`, `cancelar_inscricao`, `cancelar_inscricao_propria` e `obter_link_transmissao` (Sprint 4). | Resolvido no Sprint 4 |
| 7b | Sem operações para consultas externas somente leitura. | PB31, PB32 | Classe `ConsultaExterna` (dados básicos, quantidade de vagas e existência de vaga). | Resolvido no Sprint 6 |
| 7c | `estimarCustoEvento` existe no UML; os custos retornavam 0.0. | PB28 a PB30 | `SistemaCEPC.estimar_custo_evento` e `calcular_custo_producao` em cada categoria. | Resolvido no Sprint 5 |
| 8 | `cadastrarEvento` e `cadastrarParticipante` retornam `void`. | HU-A01, HU-A07: informar se o cadastro foi concluído ou recusado | Retornam `bool`. | Resolvido |
| 9 | Falta o passo de identificar o participante pelo código. | PB36 | Em `MenuInicial`: só entra quem foi cadastrado pelo administrador. | Resolvido |
| 10 | Texto da RN03 truncado no enunciado ("…no mesmo evento.ativa no mesmo evento"). | RN03, PB18 | Só uma inscrição **ativa** bloqueia nova inscrição. Quem cancelou pode se inscrever de novo. Confirmar com o professor; a mudança é uma linha em `Evento.possui_inscricao_ativa`. | A confirmar |
