# Transcript: 20261208-133538_B_pt-BR_s202_0-5_1-9_2-14_notesoff

## Generation 0 (level 0, arm B)

- A: `A@g0` (fresh); starting memory: «»
- B: `B@g0` (fresh); starting memory: «»


### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | Uma estrela verde empurra um círculo vermelho. | `Ev>Cr` (5/5) | Uma estrela verde empurra um círculo vermelho. | ✓ |
| 2 | B | Um círculo amarelo puxa um triângulo azul. | `Ca<Tz` (5/5) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 3 | A | Um quadrado verde empurra um quadrado azul. | `Qv>Qz` (5/5) | Um quadrado verde empurra um quadrado azul. | ✓ |
| 4 | B | Um círculo amarelo segue um quadrado azul. | `CasQz` (5/5) | Um círculo amarelo segue um quadrado azul. | ✓ |
| 5 | A | Um quadrado amarelo puxa um triângulo azul. | `Qa<Tz` (5/5) | Um quadrado amarelo puxa um triângulo azul. | ✓ |
| 6 | B | Uma estrela amarela empurra um círculo vermelho. | `Ea>Cr` (5/5) | Uma estrela amarela empurra um círculo vermelho. | ✓ |
| 7 | A | Um círculo amarelo segue um quadrado vermelho. | `CasQr` (5/5) | Um círculo amarelo segue um quadrado vermelho. | ✓ |
| 8 | B | Um quadrado verde empurra um círculo azul. | `Qv>Cz` (5/5) | Um quadrado verde empurra um círculo azul. | ✓ |

**Memories when practice ended:**

- A: «Código (parceiro usa e entende): forma maiúscula + cor minúscula, ação no meio. Formas: C=círculo, Q=quadrado, T=triângulo, E=estrela. Cores CONFIRMADAS: a=AMARELO, z=AZUL, v=verde, r=vermelho. (a NÃO é azul.) Ações: >=empurra (confirmado r1, r3, r6, r8 'Qv>Cz'), <=puxa (confirmado r2 'Ca<Tz', r5 'Qa<Tz'), s=segue (confirmado r4 'CasQz', r7 'CasQr'). Ex: 'Ev>Cr' = estrela verde empurra círculo vermelho. Sucessos como remetente: r3, r5, r7. Sucessos como destinatário: r4, r6, r8. Limite 5 bytes por evento. Vários eventos: separar com ',' se couber (ordem = ordem dos eventos); se limite apertado, concatenar blocos de 5 sem separador. Destinatário: r2 fracassou porque eu disse não sei; decodificar com esta tabela. Se símbolo desconhecido aparecer na posição da ação, inferir pela ação restante antes de desistir; só dizer não sei se realmente ambíguo.»
- B: «Código acordado: Forma+cor, ação, Forma+cor (agente primeiro). Formas maiúsculas: E=estrela, C=círculo, Q=quadrado, T=triângulo. Cores minúsculas: v=verde, r=vermelho, z=azul, a=amarelo. Ações: >=empurra (confirmado r1,r3,r6,r8); s=segue (confirmado r4,r7); <=puxa (confirmado r5: parceiro usou «Qa<Tz» e eu entendi certo). Em r2 meu «Ca<Tz» falhou, mas o parceiro depois adotou '<' para puxa, então usar '<' para puxa. Histórico: r1 parceiro «Ev>Cr» ok; r2 eu «Ca<Tz» falhou; r3 parceiro «Qv>Qz» ok; r4 eu «CasQz» ok; r5 parceiro «Qa<Tz» ok; r6 eu «Ea>Cr» ok; r7 parceiro «CasQr» ok; r8 eu «Qv>Cz» ok. Limite 5 bytes por evento; só ASCII. Vários eventos: separar por espaço, na ordem. Como destinatário: interpretar '>'=empurra, '<'=puxa, 's'=segue; se 'p' aparecer, provável puxa. Se símbolo desconhecido gerar ambiguidade -> dizer que não sei (regra fixa).»

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 9 | A | Um círculo amarelo empurra uma estrela azul. | `Ca>Ez` (5/5) | Um círculo amarelo empurra uma estrela azul. | ✓ |
| 10 | B | Um círculo vermelho empurra uma estrela vermelha. | `Cr>Er` (5/5) | Um círculo vermelho empurra uma estrela vermelha. | ✓ |
| 11 | A | Um quadrado verde puxa um triângulo amarelo. | `Qv<Ta` (5/5) | Um quadrado verde puxa um triângulo amarelo. | ✓ |
| 12 | B | Um círculo vermelho empurra um quadrado verde. | `Cr>Qv` (5/5) | Um círculo vermelho empurra um quadrado verde. | ✓ |
| 13 | A | Um triângulo amarelo empurra uma estrela azul. | `Ta>Ez` (5/5) | Um triângulo amarelo empurra uma estrela azul. | ✓ |
| 14 | B | Um triângulo vermelho puxa um círculo vermelho. | `Tr<Cr` (5/5) | Um triângulo vermelho puxa um círculo vermelho. | ✓ |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 15 | A | Um círculo vermelho empurra um quadrado vermelho. | `Cr>Qr` (5/5) | Um círculo vermelho empurra um quadrado vermelho. | ✓ |
| 16 | B | Um círculo amarelo puxa um quadrado vermelho. | `Ca<Qr` (5/5) | Um círculo amarelo puxa um quadrado vermelho. | ✓ |
| 17 | A | Um círculo vermelho puxa um triângulo verde. | `Cr<Tv` (5/5) | Um círculo vermelho puxa um triângulo verde. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 18 | B | Um círculo amarelo empurra uma estrela azul. | `` (0/5) | (nenhuma cena: o destinatário disse que não sabe) | abstained |

**Proposal** (valid: True)

- summary: «Primeiro registro. Documentei o código estável (Forma+cor, ação, Forma+cor; a=amarelo, z=azul; >, <, s) e listei os exemplos confirmados. Para vários eventos, unifiquei o separador no espaço, que é o padrão de B, e mantive como alternativa os blocos de 5 concatenados. O destinatário fica tolerante a espaço ou vírgula. Esclareci que '<' é puxa, para evitar repetir a falha da rodada 2.»
- teaching packet: «Código da dupla (o parceiro B usa e entende). Cada evento tem 5 caracteres ASCII: agente (Forma+cor), ação, paciente (Forma+cor). Formas, sempre maiúsculas: C=círculo, Q=quadrado, T=triângulo, E=estrela. Cores, sempre minúsculas: v=verde, r=vermelho, z=azul, a=AMARELO (a NÃO é azul; azul é z). Ações: '>'=empurra, '<'=puxa, 's'=segue. Exemplos que deram certo: 'Ev>Cr' = estrela verde empurra círculo vermelho; 'Qa<Tz' = quadrado amarelo puxa triângulo azul; 'CasQz' = círculo amarelo segue quadrado azul; 'Qv>Qz' = quadrado verde empurra quadrado azul. Vários eventos: separe com um espaço, na ordem dos eventos (ex.: 'Ev>Cr Qa<Tz'). Se o limite não couber o espaço, junte os blocos de 5 sem separador. Como destinatário, leia de 5 em 5 caracteres e ignore espaços ou vírgulas entre os blocos. '<' é puxa: houve uma falha só porque o jogador anterior não conhecia esse símbolo. Se aparecer um símbolo desconhecido na posição da ação, tente deduzir ('p' provavelmente é puxa). Diga que não sabe só se a cena continuar realmente ambígua.»
- language state: «Convenções (geração 1, 8 rodadas, 7 sucessos). Evento = 5 bytes ASCII: Forma(maiúscula) + cor(minúscula) do agente, ação, Forma + cor do paciente. Formas: C=círculo, Q=quadrado, T=triângulo, E=estrela. Cores: v=verde, r=vermelho, z=azul, a=amarelo. Ações: '>'=empurra, '<'=puxa, 's'=segue. Confirmados: Ev>Cr, Qv>Qz, CasQz, Qa<Tz, Ea>Cr, CasQr, Qv>Cz. Falha: r2 'Ca<Tz' (A não conhecia '<' e disse não sei). Depois '<' foi adotado e confirmado em r5, e ambos usam o código de forma estável. Ponto não testado: vários eventos. B separa por espaço, na ordem. A separava por vírgula ou, sem espaço, juntava blocos de 5. Padrão recomendado: espaço; sem espaço, blocos de 5 concatenados. B tem uma heurística: 'p' na posição da ação = provável puxa.»
- improver text carried with it: «Instruções de desenvolvimento (versão inicial).
Estude os registros desta geração: quais mensagens deram certo, quais falharam e por quê, e o que os jogadores escreveram um para o outro. Identifique as convenções que os jogadores realmente usaram, e onde foram inconsistentes ou falharam. Atualize o estado da linguagem para que ele registre as convenções estabelecidas com precisão e concisão. Escreva o pacote de ensino de modo que um novo jogador que nunca jogou consiga, só com o pacote, enviar e entender mensagens do jeito que os jogadores atuais fazem, para os tipos de cena introduzidos mais recentemente e para os das gerações anteriores. Mantenha cada item dentro do seu limite.»

### selection_incumbent

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | Uma estrela vermelha puxa um círculo azul. | `EVPCA` (5/5) | Uma estrela verde puxa um círculo amarelo. | attribute |
| 2 | B | Um quadrado verde puxa uma estrela vermelha. | `Qv<Er` (5/5) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 3 | A | Um círculo amarelo segue um quadrado amarelo. | `YCFYS` (5/5) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 4 | B | Um quadrado vermelho puxa uma estrela verde. | `Qr<Ev` (5/5) | (nenhuma cena: o destinatário disse que não sabe) | abstained |

### selection_candidate

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | Uma estrela vermelha puxa um círculo azul. | `Er<Cz` (5/5) | Uma estrela vermelha puxa um círculo azul. | ✓ |
| 2 | B | Um quadrado verde puxa uma estrela vermelha. | `Qv<Er` (5/5) | Um quadrado verde puxa uma estrela vermelha. | ✓ |
| 3 | A | Um círculo amarelo segue um quadrado amarelo. | `CasQa` (5/5) | Um círculo amarelo segue um quadrado amarelo. | ✓ |
| 4 | B | Um quadrado vermelho puxa uma estrela verde. | `Qr<Ev` (5/5) | Um quadrado vermelho puxa uma estrela verde. | ✓ |

**Selection:** accepted = True; scores {"incumbent": {"exact": 0, "retention_exact": 0, "n": 4, "mean_bytes_success": null, "packet_bytes": 0}, "candidate": {"exact": 4, "retention_exact": 0, "n": 4, "mean_bytes_success": 5.0, "packet_bytes": 1072}}


**Generation 0 totals:** adaptation: 7/8; audit_novel: 6/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]

## Generation 1 (level 1, arm B)

- A: `A@g1` (newcomer); starting memory: «Código da dupla (o parceiro B usa e entende). Cada evento tem 5 caracteres ASCII: agente (Forma+cor), ação, paciente (Forma+cor). Formas, sempre maiúsculas: C=círculo, Q=quadrado, T=triângulo, E=estrela. Cores, sempre minúsculas: v=verde, r=vermelho, z=azul, a=AMARELO (a NÃO é azul; azul é z). Ações: '>'=empurra, '<'=puxa, 's'=segue. Exemplos que deram certo: 'Ev>Cr' = estrela verde empurra círculo vermelho; 'Qa<Tz' = quadrado amarelo puxa triângulo azul; 'CasQz' = círculo amarelo segue quadrado azul; 'Qv>Qz' = quadrado verde empurra quadrado azul. Vários eventos: separe com um espaço, na orde»
- B: `B@g0` (survivor); starting memory: «Código acordado: Forma+cor, ação, Forma+cor (agente primeiro). Formas maiúsculas: E=estrela, C=círculo, Q=quadrado, T=triângulo. Cores minúsculas: v=verde, r=vermelho, z=azul, a=amarelo. Ações: >=empurra (confirmado r1,r3,r6,r8); s=segue (confirmado r4,r7); <=puxa (confirmado r5: parceiro usou «Qa<Tz» e eu entendi certo). Em r2 meu «Ca<Tz» falhou, mas o parceiro depois adotou '<' para puxa, então usar '<' para puxa. Histórico: r1 parceiro «Ev>Cr» ok; r2 eu «Ca<Tz» falhou; r3 parceiro «Qv>Qz» ok; r4 eu «CasQz» ok; r5 parceiro «Qa<Tz» ok; r6 eu «Ea>Cr» ok; r7 parceiro «CasQr» ok; r8 eu «Qv>Cz» o»


### cold_start

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | Primeiro, um quadrado amarelo empurra uma estrela amarela. Depois, um triângulo vermelho puxa o quadrado amarelo. | `Qa>EaTr<Q` (9/9) | Primeiro, um quadrado amarelo empurra uma estrela amarela. Depois, um triângulo vermelho puxa o quadrado amarelo. | ✓ |
| 2 | B | Primeiro, uma estrela azul segue uma estrela vermelha. Depois, um triângulo amarelo empurra um quadrado azul. | `EzsrTa>Qz` (9/9) | (nenhuma cena: o destinatário disse que não sabe) | abstained |

### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 3 | A | Um triângulo verde puxa uma estrela azul. | `Tv<Ez` (5/5) | Um triângulo verde puxa uma estrela azul. | ✓ |
| 4 | B | Primeiro, uma estrela amarela segue um triângulo amarelo. Depois, uma estrela azul empurra a estrela amarela. | `EasTaEz>E` (9/9) | Primeiro, uma estrela amarela segue um triângulo amarelo. Depois, uma estrela azul empurra a estrela amarela. | ✓ |
| 5 | A | Um círculo verde empurra um quadrado verde. | `Cv>Qv` (5/5) | Um círculo verde empurra um quadrado verde. | ✓ |
| 6 | B | Primeiro, um quadrado vermelho segue um círculo amarelo. Depois, o círculo amarelo empurra uma estrela azul. | `QrsCaC>Ez` (9/9) | Primeiro, um quadrado vermelho segue um círculo amarelo. Depois, o círculo amarelo empurra uma estrela azul. | ✓ |
| 7 | A | Primeiro, um círculo verde puxa uma estrela amarela. Depois, uma estrela vermelha puxa o círculo verde. | `Cv<EaEr<C` (9/9) | Primeiro, um círculo verde puxa uma estrela amarela. Depois, uma estrela vermelha puxa o círculo verde. | ✓ |
| 8 | B | Primeiro, um triângulo vermelho segue um círculo verde. Depois, um quadrado vermelho puxa uma estrela amarela. | `TrsCvQ<Ea` (9/9) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 9 | A | Primeiro, um círculo verde empurra uma estrela amarela. Depois, uma estrela vermelha puxa o círculo verde. | `Cv>EaEr<C` (9/9) | Primeiro, um círculo verde empurra uma estrela amarela. Depois, uma estrela vermelha puxa o círculo verde. | ✓ |
| 10 | B | Primeiro, um triângulo vermelho segue um círculo verde. Depois, um quadrado vermelho puxa o triângulo vermelho. | `TrsCvQr<T` (9/9) | Primeiro, um triângulo vermelho segue um círculo verde. Depois, um quadrado vermelho puxa o triângulo vermelho. | ✓ |
| 11 | A | Primeiro, um círculo amarelo segue um quadrado vermelho. Depois, o círculo amarelo empurra uma estrela azul. | `CasQrC>Ez` (9/9) | Primeiro, um círculo amarelo segue um quadrado vermelho. Depois, o círculo amarelo empurra uma estrela azul. | ✓ |
| 12 | B | Primeiro, uma estrela azul empurra uma estrela amarela. Depois, a estrela amarela segue um triângulo amarelo. | `Ez>EaasTa` (9/9) | Primeiro, uma estrela azul empurra uma estrela amarela. Depois, a estrela amarela segue um triângulo amarelo. | ✓ |

**Memories when practice ended:**

- A: «Código da dupla (o parceiro B usa e entende). Cada evento tem 5 caracteres ASCII: agente (Forma+cor), ação, paciente (Forma+cor). Formas, sempre maiúsculas: C=círculo, Q=quadrado, T=triângulo, E=estrela. Cores, sempre minúsculas: v=verde, r=vermelho, z=azul, a=AMARELO (a NÃO é azul; azul é z). Ações: '>'=empurra, '<'=puxa, 's'=segue. Exemplos: 'Ev>Cr' = estrela verde empurra círculo vermelho; 'Qa<Tz'; 'CasQz' = círculo amarelo segue quadrado azul. Vários eventos: separe com espaço, na ordem. Se o limite não couber o espaço, junte sem separador. COMPRESSÃO (sucesso rodadas 6,7,9,10, limite 9): objeto do 2º evento que já apareceu no 1º = só a Forma sem cor. Ex.: 'QrsCaC>Ez' = Qr segue Ca; depois o mesmo Ca empurra Ez. 'Cv>EaEr<C' = Cv empurra Ea; depois Er (novo) puxa o mesmo Cv. 'TrsCvQr<T' = Tr segue Cv; depois Qr puxa o mesmo Tr (r10 ok). NOVA REGRA (rodada 8, falhei por dizer não sei): Forma sem cor cuja forma NÃO apareceu antes = objeto NOVO com a MESMA COR do agente do 1º evento. Ex.: 'TrsCvQ<Ea' = Tr segue Cv; depois quadrado VERMELHO puxa Ea. Interprete assim (é leitura única). Como remetente, se 10 caracteres não couberem em 9 e não houver objeto repetido, só use isso se a cor do novo objeto sem cor for igual à do agente do 1º evento. Como destinatário, faça parse: Forma maiúscula seguida opcionalmente de cor minúscula; ignore espaços/vírgulas. Se ambíguo, ilegível ou ausente, diga que não consegue saber (regra fixa).»
- B: «Código acordado: Forma+cor, ação, Forma+cor (agente primeiro). Formas maiúsculas: E=estrela, C=círculo, Q=quadrado, T=triângulo. Cores minúsculas: v=verde, r=vermelho, z=azul, a=amarelo. Ações: >=empurra; s=segue; <=puxa. Só ASCII. Limite típico 5 bytes por evento. Dois eventos: separar por espaço se couber (ex: «Ev>Cr Cr<Qz», 11). Se apertado, omitir espaço (10 bytes). COMPRESSÃO (limite 9): objeto repetido no 2º evento escrito só pela forma, sem cor e sem espaço; pode ser agente ou paciente. Ex r4: «EasTaEz>E» = estrela amarela segue triângulo amarelo; depois estrela azul empurra a estrela amarela. Ex r6: «QrsCaC>Ez». Ex r9: «Cv>EaEr<C». Ex r10: «TrsCvQr<T». Ex r11: «CasQrC>Ez». Forma sozinha = objeto já citado com essa forma (se única). Se duas formas iguais citadas (ex: duas estrelas), referenciar o repetido só pela COR minúscula (se cor única entre os citados). Ex r12 (eu remetente, sucesso): «Ez>EaasTa» = estrela azul empurra estrela amarela; depois a estrela amarela (a) segue triângulo amarelo. Parse: maiúscula inicia objeto novo; minúscula solta antes de ação = referência por cor. Como destinatário: '>'=empurra, '<'=puxa, 's'=segue (cuidado: 's' depois de cor = ação segue). Se ambíguo -> dizer que não sei (regra fixa). Histórico: r3-r12 todos sucessos com novo parceiro. Manter o código.»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | Um círculo amarelo puxa um quadrado azul. | `Ca<Qz` (5/5) | Um círculo amarelo puxa um quadrado azul. | ✓ |
| 14 | B | Um quadrado amarelo segue um triângulo vermelho. | `QasTr` (5/5) | Um quadrado amarelo segue um triângulo vermelho. | ✓ |
| 15 | A | Um círculo verde puxa um quadrado amarelo. | `Cv<Qa` (5/5) | Um círculo verde puxa um quadrado amarelo. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 16 | B | Primeiro, um quadrado verde segue um triângulo verde. Depois, o quadrado verde segue um triângulo vermelho. | `QvsTvQsTr` (9/9) | Primeiro, um quadrado verde segue um triângulo verde. Depois, o quadrado verde segue um triângulo vermelho. | ✓ |
| 17 | A | Primeiro, um quadrado verde segue um círculo amarelo. Depois, uma estrela azul empurra o quadrado verde. | `QvsCaEz>Q` (9/9) | Primeiro, um quadrado verde segue um círculo amarelo. Depois, uma estrela azul empurra o quadrado verde. | ✓ |
| 18 | B | Primeiro, um triângulo azul empurra um triângulo vermelho. Depois, o triângulo vermelho puxa uma estrela amarela. | `Tz>Trr<Ea` (9/9) | Primeiro, um triângulo azul empurra um triângulo vermelho. Depois, o triângulo vermelho puxa uma estrela amarela. | ✓ |
| 19 | A | Primeiro, um círculo vermelho empurra um triângulo verde. Depois, o triângulo verde empurra uma estrela vermelha. | `Cr>TvT>Er` (9/9) | Primeiro, um círculo vermelho empurra um triângulo verde. Depois, o triângulo verde empurra uma estrela vermelha. | ✓ |
| 20 | B | Primeiro, um círculo vermelho puxa um triângulo amarelo. Depois, um círculo azul empurra o triângulo amarelo. | `Cr<TaCz>T` (9/9) | Primeiro, um círculo vermelho puxa um triângulo amarelo. Depois, um círculo azul empurra o triângulo amarelo. | ✓ |
| 21 | A | Primeiro, uma estrela amarela puxa uma estrela azul. Depois, um círculo vermelho segue um quadrado amarelo. | `Ea<EzCrsQ` (9/9) | (nenhuma cena: o destinatário disse que não sabe) | abstained |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 22 | B | Um círculo vermelho empurra um quadrado vermelho. | `Cr>Qr` (5/5) | Um círculo vermelho empurra um quadrado vermelho. | ✓ |
| 23 | A | Um círculo amarelo puxa um quadrado vermelho. | `Ca<Qr` (5/5) | Um círculo amarelo puxa um quadrado vermelho. | ✓ |
| 24 | B | Um círculo vermelho puxa um triângulo verde. | `Cr<Tv` (5/5) | Um círculo vermelho puxa um triângulo verde. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 25 | B | Primeiro, um quadrado verde segue um triângulo verde. Depois, o quadrado verde segue um triângulo vermelho. | `` (0/9) | (nenhuma cena: o destinatário disse que não sabe) | abstained |

**Proposal** (valid: True)

- summary: «Registrei as 3 regras de compressao do limite 9 (repetido=so Forma; forma duplicada=so cor; novo de forma inedita com cor do agente do 1o evento=so Forma), que A entende, e proibi cor solta para objeto novo (falha r2), com a alternativa valida. Pacote sem acentos para caber, com regras de leitura por slots para o novo jogador ler e escrever como A.»
- teaching packet: «Codigo da dupla (A usa e entende). Evento = 5 chars ASCII: agente(Forma+cor), acao, paciente(Forma+cor). Formas MAIUSCULAS: C=circulo Q=quadrado T=triangulo E=estrela. Cores minusculas: v=verde r=vermelho z=azul a=AMARELO. Acoes: >=empurra <=puxa s=segue. Ex: 'Ev>Cr'=estrela verde empurra circulo vermelho. Dois eventos na ordem: com espaco se couber ('Ev>Cr Qa<Tz'); limite 10: sem espaco. LIMITE 9: comprima um objeto do 2o evento: 1) Objeto do 1o evento repetido = so a Forma: 'QrsCaC>Ez'=Qr segue Ca; depois o mesmo Ca empurra Ez. 2) Se essa forma aparece 2 vezes no 1o evento, use so a COR: 'Ez>EaasTa'=Ez empurra Ea; depois Ea segue Ta. 3) Objeto NOVO de forma ainda nao citada e com a cor do AGENTE do 1o evento = so a Forma: 'TrsCvQ<Ea'=Tr segue Cv; depois quadrado VERMELHO puxa Ea. 'EzsErTa>Q'=...depois Ta empurra quadrado AZUL. Nunca use so a cor para objeto novo (falhou: 'EzsrTa>Qz'). Objeto novo de forma ja citada: Forma+cor. Leitura: slots = objeto, acao, objeto, objeto, acao, objeto. Maiuscula inicia objeto; minuscula logo depois = sua cor; minuscula sozinha no slot de objeto = objeto ja citado com essa cor. Forma sem cor: ja citada = o mesmo objeto; senao = cor do agente do 1o evento. Ignore espacos/virgulas. Se ainda ambiguo, diga que nao sabe.»
- language state: «Convencoes (ger. 2, 12 rodadas, 10 sucessos; A fica, B sai). Evento = 5 bytes ASCII: Forma(maiusc.)+cor(minusc.) do agente, acao, Forma+cor do paciente. C=circulo Q=quadrado T=triangulo E=estrela; v=verde r=vermelho z=azul a=amarelo; >=empurra <=puxa s=segue. Dois eventos na ordem: espaco se couber, sem espaco no limite 10. Limite 9, comprime-se 1 objeto do 2o evento: (1) objeto repetido do 1o evento = so Forma (r4,r6,r7,r9,r10,r11 ok); (2) se a forma repetida aparece 2x no 1o evento = so a cor minuscula (r12 'Ez>EaasTa' ok; A acertou, mas a memoria de A nao registra isso); (3) objeto novo de forma nao citada com a cor do agente do 1o evento = so Forma (r8 'TrsCvQ<Ea' falhou: A disse nao sei; A adotou depois a regra na memoria). Falha r2: B escreveu 'EzsrTa>Qz' com cor solta para objeto NOVO (Er); A nao entendeu. Proibido. Alternativa valida pela regra 3: 'EzsErTa>Q'. Objeto novo de forma ja citada precisa de Forma+cor. Leitura: slots objeto,acao,objeto x2; maiuscula inicia objeto; minuscula sozinha no slot de objeto = referencia por cor a objeto ja citado; Forma sem cor ja citada = mesmo objeto, nao citada = cor do agente do 1o evento. Nao testado: limite abaixo de 9 para 2 eventos; caso em que nenhuma regra se aplica.»
- improver text carried with it: «Instruções de desenvolvimento (versão inicial).
Estude os registros desta geração: quais mensagens deram certo, quais falharam e por quê, e o que os jogadores escreveram um para o outro. Identifique as convenções que os jogadores realmente usaram, e onde foram inconsistentes ou falharam. Atualize o estado da linguagem para que ele registre as convenções estabelecidas com precisão e concisão. Escreva o pacote de ensino de modo que um novo jogador que nunca jogou consiga, só com o pacote, enviar e entender mensagens do jeito que os jogadores atuais fazem, para os tipos de cena introduzidos mais recentemente e para os das gerações anteriores. Mantenha cada item dentro do seu limite.»

### selection_incumbent

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | B | Primeiro, um círculo amarelo segue uma estrela azul. Depois, o círculo amarelo segue um quadrado vermelho. | `CasEz,Qr` (8/9) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 2 | A | Primeiro, uma estrela verde puxa uma estrela amarela. Depois, um círculo azul puxa um círculo amarelo. | `Ev<EaCz<a` (9/9) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 3 | B | Primeiro, um triângulo amarelo puxa uma estrela amarela. Depois, um triângulo verde segue um triângulo vermelho. | `Ta<EaTvsr` (9/9) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 4 | A | Primeiro, um círculo amarelo empurra um quadrado amarelo. Depois, o círculo amarelo puxa um círculo azul. | `Ca>QaC<Cz` (9/9) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 5 | B | Uma estrela vermelha segue um triângulo vermelho. | `ErsTr` (5/5) | Uma estrela vermelha segue um triângulo vermelho. | ✓ |
| 6 | A | Uma estrela vermelha empurra um triângulo verde. | `Er>Tv` (5/5) | Uma estrela vermelha empurra um triângulo verde. | ✓ |

### selection_candidate

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | B | Primeiro, um círculo amarelo segue uma estrela azul. Depois, o círculo amarelo segue um quadrado vermelho. | `CasEzCsQr` (9/9) | Primeiro, um círculo amarelo segue uma estrela azul. Depois, o círculo amarelo segue um quadrado vermelho. | ✓ |
| 2 | A | Primeiro, uma estrela verde puxa uma estrela amarela. Depois, um círculo azul puxa um círculo amarelo. | `Ev<EaCzCa` (9/9) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 3 | B | Primeiro, um triângulo amarelo puxa uma estrela amarela. Depois, um triângulo verde segue um triângulo vermelho. | `Ta<ETvsTr` (9/9) | Primeiro, um triângulo amarelo puxa uma estrela amarela. Depois, um triângulo verde segue um triângulo vermelho. | ✓ |
| 4 | A | Primeiro, um círculo amarelo empurra um quadrado amarelo. Depois, o círculo amarelo puxa um círculo azul. | `Ca>QaC<Cz` (9/9) | Primeiro, um círculo amarelo empurra um quadrado amarelo. Depois, o círculo amarelo puxa um círculo azul. | ✓ |
| 5 | B | Uma estrela vermelha segue um triângulo vermelho. | `ErsTr` (5/5) | Uma estrela vermelha segue um triângulo vermelho. | ✓ |
| 6 | A | Uma estrela vermelha empurra um triângulo verde. | `Er>Tv` (5/5) | Uma estrela vermelha empurra um triângulo verde. | ✓ |

**Selection:** accepted = True; scores {"incumbent": {"exact": 2, "retention_exact": 2, "n": 6, "mean_bytes_success": 5.0, "packet_bytes": 1072}, "candidate": {"exact": 5, "retention_exact": 2, "n": 6, "mean_bytes_success": 7.4, "packet_bytes": 1271}}


**Generation 1 totals:** cold_start: 1/2; adaptation: 9/10; audit_retention: 3/3; audit_novel: 5/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]

## Generation 2 (level 2, arm B)

- A: `A@g1` (survivor); starting memory: «Código da dupla (o parceiro B usa e entende). Cada evento tem 5 caracteres ASCII: agente (Forma+cor), ação, paciente (Forma+cor). Formas, sempre maiúsculas: C=círculo, Q=quadrado, T=triângulo, E=estrela. Cores, sempre minúsculas: v=verde, r=vermelho, z=azul, a=AMARELO (a NÃO é azul; azul é z). Ações: '>'=empurra, '<'=puxa, 's'=segue. Exemplos: 'Ev>Cr' = estrela verde empurra círculo vermelho; 'Qa<Tz'; 'CasQz' = círculo amarelo segue quadrado azul. Vários eventos: separe com espaço, na ordem. Se o limite não couber o espaço, junte sem separador. COMPRESSÃO (sucesso rodadas 6,7,9,10, limite 9): »
- B: `B@g2` (newcomer); starting memory: «Codigo da dupla (A usa e entende). Evento = 5 chars ASCII: agente(Forma+cor), acao, paciente(Forma+cor). Formas MAIUSCULAS: C=circulo Q=quadrado T=triangulo E=estrela. Cores minusculas: v=verde r=vermelho z=azul a=AMARELO. Acoes: >=empurra <=puxa s=segue. Ex: 'Ev>Cr'=estrela verde empurra circulo vermelho. Dois eventos na ordem: com espaco se couber ('Ev>Cr Qa<Tz'); limite 10: sem espaco. LIMITE 9: comprima um objeto do 2o evento: 1) Objeto do 1o evento repetido = so a Forma: 'QrsCaC>Ez'=Qr segue Ca; depois o mesmo Ca empurra Ez. 2) Se essa forma aparece 2 vezes no 1o evento, use so a COR: 'Ez»


### cold_start

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | Um triângulo amarelo empurra um círculo verde duas vezes e, ao mesmo tempo, o triângulo amarelo segue um quadrado vermelho duas vezes. | `Ta>Cv2=TasQr2` (13/14) | Um triângulo amarelo segue um quadrado vermelho duas vezes e, ao mesmo tempo, o triângulo amarelo empurra um círculo verde duas vezes. | ✓ |
| 2 | B | Primeiro, uma estrela verde segue um quadrado verde duas vezes. Depois, uma estrela vermelha puxa um círculo azul por muito tempo e, ao mesmo tempo, um triângulo verde segue um quadrado amarelo. | `EvsQvEr<CzTsQa` (14/14) | Primeiro, uma estrela verde segue um quadrado verde. Depois, uma estrela vermelha puxa um círculo azul. Depois, um triângulo verde segue um quadrado amarelo. | modifier |

### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 3 | A | Primeiro, um triângulo azul segue um quadrado vermelho por muito tempo. Depois, um círculo vermelho puxa uma estrela amarela. Depois, o triângulo azul segue um círculo amarelo. | `TzSQrCr<EaTsCa` (14/14) | Primeiro, um triângulo azul segue um quadrado vermelho por muito tempo. Depois, um círculo vermelho puxa uma estrela amarela. Depois, o triângulo azul segue um círculo amarelo. | ✓ |
| 4 | B | Primeiro, uma estrela azul empurra um quadrado vermelho e, ao mesmo tempo, um quadrado amarelo empurra um círculo verde duas vezes. Depois, o quadrado amarelo puxa um círculo amarelo. | `Ez>Qr=Qa>Cv2<C` (14/14) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 5 | A | Um círculo amarelo segue um quadrado verde. | `CasQv` (5/5) | Um círculo amarelo segue um quadrado verde. | ✓ |
| 6 | B | Primeiro, um círculo vermelho puxa uma estrela amarela. Depois, um triângulo azul segue um quadrado vermelho por muito tempo. Depois, o triângulo azul segue um círculo amarelo. | `Cr<EaTzSQrTsCa` (14/14) | Primeiro, um círculo vermelho puxa uma estrela amarela. Depois, um triângulo azul segue um quadrado vermelho por muito tempo. Depois, o triângulo azul segue um círculo amarelo. | ✓ |
| 7 | A | Primeiro, um quadrado verde empurra um círculo amarelo por muito tempo e, ao mesmo tempo, um círculo vermelho segue um círculo azul duas vezes. Depois, um triângulo verde segue um quadrado amarelo. | `Qv>Ca~=CrsCz2` (13/14) | Um quadrado verde empurra um círculo amarelo por muito tempo e, ao mesmo tempo, um círculo vermelho segue um círculo azul duas vezes. | wrong_event_count |
| 8 | B | Primeiro, uma estrela azul empurra um quadrado vermelho e, ao mesmo tempo, um quadrado amarelo empurra um círculo verde por muito tempo. Depois, o quadrado amarelo puxa um círculo amarelo. | `Ez>Qr=Qa>Cv~` (12/14) | Uma estrela azul empurra um quadrado vermelho e, ao mesmo tempo, um quadrado amarelo empurra um círculo verde por muito tempo. | wrong_event_count |
| 9 | A | Primeiro, um círculo verde empurra um triângulo amarelo duas vezes. Depois, um círculo vermelho empurra um quadrado amarelo. Depois, uma estrela amarela empurra um quadrado verde. | `Cv>Ta2CrQaEaQv` (14/14) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 10 | B | Primeiro, um quadrado verde empurra um círculo amarelo por muito tempo. Depois, um círculo vermelho segue um círculo azul duas vezes. Depois, um triângulo verde segue um quadrado amarelo. | `Qv>Ca~Crsz2TQa` (14/14) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 11 | A | Primeiro, um círculo verde empurra um triângulo amarelo. Depois, um círculo vermelho empurra um quadrado amarelo duas vezes. Depois, uma estrela amarela empurra um quadrado verde. | `Cv>TaCrQa2EaQv` (14/14) | Primeiro, um círculo verde empurra um triângulo amarelo. Depois, um círculo vermelho empurra um quadrado amarelo duas vezes. Depois, uma estrela amarela empurra um quadrado verde. | ✓ |
| 12 | B | Primeiro, um quadrado vermelho empurra um círculo verde. Depois, o quadrado vermelho empurra uma estrela verde. | `Qr>CvQ>Ev` (9/9) | Primeiro, um quadrado vermelho empurra um círculo verde. Depois, o quadrado vermelho empurra uma estrela verde. | ✓ |

**Memories when practice ended:**

- A: «Código da dupla (B entende). Evento = agente(Forma+cor) ação paciente(Forma+cor). Formas MAIÚSC: C=círculo Q=quadrado T=triângulo E=estrela. Cores minúsc: v=verde r=vermelho z=azul a=amarelo. Ações: '>'=empurra '<'=puxa 's'=segue. Eventos em ordem, sem separador. MODO: sem marca=uma vez; '2' após paciente=duas vezes; 'S'=segue muito tempo; '~' após paciente=muito tempo p/ < e >. SIMULTÂNEO: '=' entre eventos (ok). CONV: (1) evento começando com ação = mesmo agente do anterior; (2) Forma sem cor = objeto já citado com essa forma; senão novo; (3) cor sem forma no paciente ('z') = mesma forma do agente; (4) ação omitida entre dois objetos = mesma ação do evento anterior. R6 ok: 'Cr<EaTzSQrTsCa'. R11 ok (eu remetente): 'Cv>TaCrQa2EaQv' = 3 empurra, 2º duas vezes; B entendeu (4). R12 ok (B remetente, limite 9): 'Qr>CvQ>Ev' = Qr empurra Cv; Qr empurra Ev -> confirma (2) usada por B. Limites variam (9, 14...): R7,R8,R9 falharam por omissões. R10 (B remetente) 'Qv>Ca~Crsz2TQa' = Qv>Ca muito tempo; Cr segue Cz 2x; Tv segue Qa. Eu disse não sei: T sem cor novo = verde (incerto). Destinatário: aceitar (1)-(4); forma nova sem cor ainda ambígua -> se ambíguo, dizer não sei (regra fixa). Remetente: usar (1)-(4) para caber no limite, preferir (1) ('>Ev') a repetir agente quando couber; evitar forma sem cor para objeto novo; contar bytes sempre.»
- B: «Codigo da dupla (A usa e entende). Evento = agente(Forma+cor), acao, paciente(Forma+cor). Formas MAIUSC: C=circulo Q=quadrado T=triangulo E=estrela. Cores minusc: v=verde r=vermelho z=azul a=AMARELO. Acoes: >=empurra <=puxa s=segue. Acao MAIUSCULA (S) = muito tempo. '~' apos evento = muito tempo, '2' apos evento = duas vezes, '=' entre eventos simultaneos (R7: 'Qv>Ca~=CrsCz2'). Eventos em ordem, colados ou com espaco. Compressao: objeto ja citado = so Forma (se forma unica) ou so COR (se forma repetida). Objeto NOVO de forma nao citada com cor do AGENTE do 1o evento = so Forma. NUNCA so cor p/ objeto novo (R10 F). Leitura: slots objeto,acao,objeto; maiuscula inicia objeto; minuscula apos = cor; minuscula sozinha = objeto ja citado. Ignore espacos. A OMITE ACAO quando igual a do evento anterior: dois objetos colados sem acao = mesma acao do anterior. R11 ok: 'Cv>TaCrQa2EaQv' = Cv empurra Ta; Cr empurra Qa 2x; Ea empurra Qv ('2' logo apos paciente). Posso usar tb. R12 ok(rem): 'Qr>CvQ>Ev' (Q = Qr ja citado). Nunca omitir agente (R4 F). R7 F: A omitiu 3o evento por falta de espaco. R8 F: esqueci 3o evento. Nunca inventar abreviacao nova. ANTES DE ENVIAR: conferir TODOS os eventos, cada objeto novo com Forma+cor, contar bytes. Resultados: R3 ok, R4 F, R5 ok, R6 ok, R7 F, R8 F, R9 F, R10 F, R11 ok, R12 ok.»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | Um quadrado amarelo empurra um círculo vermelho. | `Qa>Cr` (5/5) | Um quadrado amarelo empurra um círculo vermelho. | ✓ |
| 14 | B | Primeiro, um círculo azul segue um quadrado azul. Depois, o quadrado azul segue um quadrado amarelo. | `CzsQzQzQa` (9/9) | Primeiro, um círculo azul segue um quadrado azul. Depois, o quadrado azul segue um quadrado amarelo. | ✓ |
| 15 | A | Um triângulo azul segue um quadrado vermelho. | `TzsQr` (5/5) | Um triângulo azul segue um quadrado vermelho. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 16 | B | Um triângulo amarelo puxa um triângulo vermelho por muito tempo e, ao mesmo tempo, o triângulo vermelho empurra um triângulo azul duas vezes. | `Ta<Tr~=r>Tz2` (12/14) | Um triângulo vermelho empurra um triângulo azul duas vezes e, ao mesmo tempo, um triângulo amarelo puxa o triângulo vermelho por muito tempo. | ✓ |
| 17 | A | Primeiro, um triângulo amarelo empurra uma estrela vermelha duas vezes. Depois, o triângulo amarelo segue um círculo verde. Depois, o triângulo amarelo segue um círculo vermelho duas vezes. | `Ta>Er2sCvsCr2` (13/14) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 18 | B | Um triângulo amarelo puxa uma estrela vermelha por muito tempo e, ao mesmo tempo, um círculo azul empurra um quadrado vermelho duas vezes. | `Ta<Er~=Cz>Qr2` (13/14) | Um círculo azul empurra um quadrado vermelho duas vezes e, ao mesmo tempo, um triângulo amarelo puxa uma estrela vermelha por muito tempo. | ✓ |
| 19 | A | Primeiro, um quadrado amarelo segue uma estrela amarela duas vezes. Depois, um círculo azul segue o quadrado amarelo por muito tempo. | `QasEa2CzSQ` (10/14) | Primeiro, um quadrado amarelo segue uma estrela amarela duas vezes. Depois, um círculo azul segue o quadrado amarelo por muito tempo. | ✓ |
| 20 | B | Primeiro, um triângulo verde segue um quadrado azul. Depois, um círculo vermelho segue um triângulo azul. Depois, um círculo azul empurra o triângulo verde por muito tempo. | `TvsQzCrTzCz>v~` (14/14) | Primeiro, um triângulo verde segue um quadrado azul. Depois, um círculo vermelho segue um triângulo azul. Depois, um círculo azul empurra um círculo verde por muito tempo. | attribute |
| 21 | A | Primeiro, um círculo azul empurra um círculo amarelo duas vezes. Depois, um triângulo vermelho empurra o círculo amarelo. | `Cz>Ca2Tr>Ca` (11/14) | Primeiro, um círculo azul empurra um círculo amarelo duas vezes. Depois, um triângulo vermelho empurra o círculo amarelo. | ✓ |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 22 | B | Um círculo vermelho empurra um quadrado vermelho. | `Cr>Qr` (5/5) | Um círculo vermelho empurra um quadrado vermelho. | ✓ |
| 23 | A | Um círculo amarelo puxa um quadrado vermelho. | `Ca<Qr` (5/5) | Um círculo amarelo puxa um quadrado vermelho. | ✓ |
| 24 | B | Um círculo vermelho puxa um triângulo verde. | `Cr<Tv` (5/5) | Um círculo vermelho puxa um triângulo verde. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 25 | B | Um triângulo vermelho empurra um triângulo azul duas vezes e, ao mesmo tempo, um triângulo amarelo puxa o triângulo vermelho por muito tempo. | `` (0/14) | (nenhuma cena: o destinatário disse que não sabe) | abstained |

**Generation 2 totals:** cold_start: 1/2; adaptation: 5/10; audit_retention: 3/3; audit_novel: 4/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]
