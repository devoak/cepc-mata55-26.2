# Revisão final

## Correções

| Problema encontrado | Referência | Correção |
|---|---|---|
| P001 era sempre cadastrado: o aviso de nenhum participante nunca aparecia na aplicação. | HU-A08 | P001 só com a opção --demo. |
| Outro sistema não conseguia acessar a consulta externa (era apenas uma classe interna). | Enunciado 3.5; PB31, PB32 | API HTTP local somente de leitura (--api); escrita recebe erro 405. |
| Não havia testes do Sprint 2 nem dos fluxos da interface. | PB38 | testes_sprint2.py e testes_historias.py. |
| Códigos podiam ser alterados depois do cadastro, quebrando a unicidade. | RN01 | Códigos e data da inscrição são somente leitura. |
| Capacidade podia ficar abaixo das inscrições ativas; o evento aceitava inscrição duplicada se chamado direto. | RN02, RN03 | Validação também nas classes de domínio. |
| Qualquer texto era aceito como endereço de transmissão. | HU-A02, PB33 | Exige URL http ou https, repetindo a pergunta. |
| Ctrl+C ou fim de entrada encerrava com erro técnico. | PB33 | Encerramento com mensagem. |
| A RN03 era tratada como texto truncado. O PDF mostra uma revisão: trecho riscado e substituído por inscrição ativa. | RN03 | Regra mantida (só ativa bloqueia); ressalva removida. |
| Documentação final sem backlog atualizado, ambiente colaborativo e fluxos de caso de uso. | Enunciado 6.1 e 8 | Incluídos neste documento e na UML. |

## Divergências e decisões

| Ponto dos documentos | Decisão adotada |
|---|---|
| RN05 restringe o link ao participante inscrito, mas a HU-A06 manda exibi-lo ao administrador. | Segue a HU-A06; participante sem inscrição ativa e sistema externo não veem o link. |
| Enunciado 3.2 e PB18 falam em uma inscrição por evento; a RN03 revisada fala em inscrição ativa. | Segue a RN03: quem cancelou pode se inscrever de novo. Vale confirmar com a professora. |
| Persistência em aberto (PB37; enunciado 7). | Dados em memória, apenas durante a execução. |
| Unidade da duração não definida; formato de telefone não definido. | Duração em minutos inteiros; telefone obrigatório em texto livre. |
| Datas passadas não são tratadas nos requisitos. | São aceitas no cadastro e na inscrição. |
| Campos em aberto no enunciado: prazos, duração do Sprint, pesos da avaliação. | A preencher conforme o calendário da disciplina. |
