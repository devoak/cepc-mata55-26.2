# Roteiro de demonstração (PB35)

Execute `python main.py --demo --api`. Sugestão de ordem (cerca de 8 minutos):

1. **Perfis (HU-A04).** Mostrar a escolha de perfil e que as opções do administrador não aparecem para o participante.
2. **Administrador: eventos (PB05 a PB10).** Cadastrar uma exposição `E1` (capacidade 2), uma apresentação musical on-line `M1` com URL e uma oficina `O1`.
   Tentar repetir o código `E1` (recusa por duplicidade, PB08) e digitar uma data inválida (PB33). Consultar a programação e os detalhes de `M1`.
3. **Administrador: participantes (PB13 a PB15).** Cadastrar `P002` e `P003`; tentar repetir `P002` e usar e-mail inválido; consultar a lista.
4. **Participante: inscrições (PB16 a PB20).** Entrar como `P001`: inscrever-se em `M1` (mostra código `INS0001` e data), tentar de novo (recusa PB18).
   Com `P002` e `P003` lotar `E1` (capacidade 2) e mostrar a recusa por lotação (PB17).
5. **Transmissão (PB26 e PB27).** `P001` obtém o link de `M1`; `P002`, sem inscrição em `M1`, tem o acesso negado.
6. **Acompanhamento (PB21 a PB25).** Administrador consulta as inscrições de `M1` (vagas conferem); cancela `INS0001`; mostrar que as vagas
   voltam, que o link deixa de ser entregue a `P001` e que a inscrição continua listada como "cancelada" em "Minhas inscrições".
7. **Custos (PB28 a PB30).** Opção 10 do administrador em `E1`, `M1` e `O1` (valores em R$ com duas casas decimais).
8. **Consultas externas (PB31 e PB32).** Com a aplicação aberta, acessar no navegador `http://127.0.0.1:8000/eventos/E1` e `/eventos/E1/vagas`.
9. **Qualidade (PB38).** Executar `python executar_testes.py`.
