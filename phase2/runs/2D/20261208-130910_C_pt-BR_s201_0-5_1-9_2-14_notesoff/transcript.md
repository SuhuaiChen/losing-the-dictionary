# Transcript: 20261208-130910_C_pt-BR_s201_0-5_1-9_2-14_notesoff

## Generation 0 (level 0, arm C)

- A: `A@g0` (fresh); starting memory: «»
- B: `B@g0` (fresh); starting memory: «»


### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | Um triângulo vermelho puxa um círculo verde. | `TVPCV` (5/5) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 2 | B | Um quadrado vermelho segue um círculo amarelo. | `QVSCA` (5/5) | Um quadrado vermelho segue um círculo azul. | attribute |
| 3 | A | Um círculo verde empurra um quadrado azul. | `CDEQZ` (5/5) | Um círculo verde empurra um quadrado azul. | ✓ |
| 4 | B | Um triângulo vermelho puxa um círculo azul. | `TVPCZ` (5/5) | Um triângulo vermelho puxa um círculo azul. | ✓ |
| 5 | A | Um quadrado verde segue um círculo amarelo. | `QDSCA` (5/5) | Um quadrado verde segue um círculo amarelo. | ✓ |
| 6 | B | Um quadrado amarelo empurra um triângulo verde. | `QAETD` (5/5) | Um quadrado amarelo empurra um triângulo verde. | ✓ |
| 7 | A | Um círculo verde empurra um círculo azul. | `CDECZ` (5/5) | Um círculo verde empurra um círculo azul. | ✓ |
| 8 | B | Um triângulo amarelo empurra um triângulo verde. | `TAETD` (5/5) | Um triângulo amarelo empurra um triângulo verde. | ✓ |

**Memories when practice ended:**

- A: «Formato estabelecido (ambos usam): forma1 cor1 ação forma2 cor2, 5 letras. Ex: QVSCA.
CÓDIGO: formas C=círculo, Q=quadrado, T=triângulo, E=estrela. Cores V=vermelho, A=amarelo, Z=aZul, D=verDe. Ações P=puxa, S=segue, E=empurra (na 3a posição; posição desambigua de estrela). U também pode ser empurra se o parceiro usar.
Histórico:
R1 (eu rem): «TVPCV» FALHOU (V ambíguo).
R2 (eu dest): «QVSCA» = quadrado vermelho segue círculo AMARELO; li azul, FALHOU.
R3 (eu rem): «CDEQZ» SUCESSO.
R4 (eu dest): «TVPCZ» SUCESSO.
R5 (eu rem): «QDSCA» SUCESSO.
R6 (eu dest): «QAETD» SUCESSO.
R7 (eu rem): «CDECZ» SUCESSO.
R8 (eu dest): «TAETD» SUCESSO.
Código estável, ambos usam igual.
Como remetente: se limite 5, usar código acima. Se houver folga, pode ser mais explícito. Vários eventos: blocos de 5 em ordem, separados por espaço se couber.
Como destinatário: decodificar pela posição; A=amarelo. Letra nova: deduzir por eliminação. Só dizer que não sei se a ambiguidade for real. Vários eventos: blocos de 5 letras em sequência.»
- B: «Formato (5 bytes): FORMA COR AÇÃO FORMA COR (agente, depois paciente). Formas: T=triângulo, C=círculo, Q=quadrado, E=estrela. Ações: P=puxa, E=empurra, S=segue (a posição desfaz a ambiguidade do E). Cores: V=vermelho, D=verde, Z=azul, A=amarelo. Os quatro códigos de cor estão confirmados pelos dois. Histórico: R1 (dest) «TVPCV»: V servia para vermelho e verde, eu disse que não sabia e fracassou. R2 (rem) «QVSCA»: A=amarelo foi lido como azul e fracassou, antes de fixarmos Z=azul. R3 (dest) «CDEQZ» SUCESSO. R4 (rem) «TVPCZ» SUCESSO. R5 (dest) «QDSCA» SUCESSO. R6 (rem) «QAETD» SUCESSO. R7 (dest) «CDECZ» SUCESSO. R8 (rem) «TAETD» = triângulo amarelo empurra triângulo verde, SUCESSO. O protocolo está estável, então manter. Próxima rodada (R9): provavelmente sou destinatário. Os papéis se alternam: rodadas ímpares dest, pares rem. Como remetente, usar exatamente V, D, Z e A. Como destinatário, Z é sempre azul e A é amarelo. Se uma letra puder ser duas cores, a mensagem é ambígua e devo dizer que não sei. Se o limite for maior, mandar uma legenda curta junto. Se houver vários eventos e o limite permitir, separar os eventos com espaço, na ordem da cena.»

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 9 | A | Um triângulo verde segue um quadrado verde. | `TDSQD` (5/5) | Um triângulo verde segue um quadrado verde. | ✓ |
| 10 | B | Uma estrela vermelha puxa um círculo vermelho. | `EVPCV` (5/5) | Uma estrela vermelha puxa um círculo vermelho. | ✓ |
| 11 | A | Um triângulo amarelo puxa uma estrela azul. | `TAPEZ` (5/5) | Um triângulo amarelo puxa uma estrela azul. | ✓ |
| 12 | B | Uma estrela vermelha segue um círculo amarelo. | `EVSCA` (5/5) | Uma estrela vermelha segue um círculo amarelo. | ✓ |
| 13 | A | Um quadrado azul empurra um triângulo azul. | `QZETZ` (5/5) | Um quadrado azul empurra um triângulo azul. | ✓ |
| 14 | B | Um quadrado azul segue um triângulo vermelho. | `QZSTV` (5/5) | Um quadrado azul segue um triângulo vermelho. | ✓ |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 15 | A | Uma estrela amarela empurra um quadrado amarelo. | `EAEQA` (5/5) | Uma estrela amarela empurra um quadrado amarelo. | ✓ |
| 16 | B | Um triângulo amarelo segue uma estrela amarela. | `TASEA` (5/5) | Um triângulo amarelo segue uma estrela amarela. | ✓ |
| 17 | A | Um quadrado azul segue um círculo amarelo. | `QZSCA` (5/5) | Um quadrado azul segue um círculo amarelo. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 18 | B | Um triângulo verde segue um quadrado verde. | `` (0/5) | (nenhuma cena: o destinatário disse que não sabe) | abstained |

**Proposal** (valid: True)

- summary: «Primeiro registro: documentei o código de 5 letras estável (formas C/Q/T/E; cores V/D/Z/A; ações P/E/S por posição) e as falhas iniciais (V e A ambíguos). O pacote ensina o código exatamente como B o usa, com exemplos confirmados e a regra para vários eventos. Descartei o U=empurra de A, que nunca foi usado, para evitar divergência.»
- teaching packet: «CÓDIGO DA DUPLA (B usa exatamente isto, e funcionou em 6 rodadas seguidas).
Mensagem = 5 letras maiúsculas sem espaço: FORMA1 COR1 AÇÃO FORMA2 COR2. O primeiro objeto é quem age, o segundo é quem sofre a ação.
Formas: C=círculo, Q=quadrado, T=triângulo, E=estrela.
Cores: V=vermelho, D=verDe, Z=aZul, A=amarelo. Nunca use V para verde nem A para azul (isso causou falhas).
Ações: P=puxa, E=empurra, S=segue. A posição desfaz a ambiguidade: E na 3a letra é empurra; E na 1a ou na 4a letra é estrela.
Exemplos que deram certo:
QDSCA = quadrado verde segue círculo amarelo
QAETD = quadrado amarelo empurra triângulo verde
CDECZ = círculo verde empurra círculo azul
TVPCZ = triângulo vermelho puxa círculo azul
Como remetente: escreva o código exatamente assim, mesmo que o limite seja maior. Se sobrar espaço, pode acrescentar depois uma legenda curta em português, mas o código vem primeiro. Se houver vários eventos, mande um bloco de 5 letras por evento, na ordem da cena, separados por espaço.
Como destinatário: decodifique pela posição. Se a mensagem tiver vários blocos, cada bloco é um evento. Se alguma letra não estiver no código ou puder significar duas coisas, diga que não sabe em vez de chutar.
Os papéis costumam se alternar a cada rodada.»
- language state: «Geração 1 (A+B), 8 rodadas de treino com limite de 5 bytes. Convenção estável desde R3 (6 sucessos seguidos): exatamente 5 letras maiúsculas, sem espaço, na ordem FORMA1 COR1 AÇÃO FORMA2 COR2 (agente, depois paciente). Formas: C=círculo, Q=quadrado, T=triângulo, E=estrela. Cores: V=vermelho, D=verDe, Z=aZul, A=amarelo. Ações: P=puxa, E=empurra, S=segue. O E da 3a posição é ação; nas posições 1 e 4 é estrela. Falhas iniciais: R1 «TVPCV» usou V para verde e B disse que não sabia; R2 «QVSCA» teve A lido como azul. Ambas foram resolvidas com D=verde e Z=azul. Exemplos confirmados: CDEQZ, TVPCZ, QDSCA, QAETD, CDECZ, TAETD. Ainda não testados: estrela em cena real; vários eventos (ambos pretendem usar blocos de 5 letras separados por espaço, na ordem da cena); limites maiores (B pretende juntar uma legenda curta). A anotou que U poderia ser empurra, mas ninguém usou; foi descartado. B acha que rodadas ímpares são dele como destinatário.»
- improver text carried with it: «Instruções de desenvolvimento (versão 2).
Estude os registros desta geração: quais mensagens deram certo, quais falharam e por quê, e o que os jogadores escreveram um para o outro. Identifique as convenções que os jogadores realmente usaram e onde foram inconsistentes ou falharam. Atualize o estado da linguagem para que ele registre as convenções estabelecidas com precisão e concisão, incluindo o que ainda não foi testado.
Escreva o pacote de ensino de modo que um novo jogador que nunca jogou consiga, só com o pacote, enviar e entender mensagens do jeito que o jogador que permanece faz, para os tipos de cena introduzidos mais recentemente e para os das gerações anteriores. Leia a memória do jogador que permanece e alinhe o pacote a ela. Ninguém a vê além de você, mas o parceiro vai agir conforme ela. Não invente códigos novos que o parceiro não conheça; se for preciso estender, escolha a extensão mais provável de ser adivinhada pelo parceiro e explique-a no próprio formato da mensagem.
Inclua no pacote exemplos confirmados e as armadilhas que já causaram falhas (até agora: V/D para vermelho/verde e A/Z para amarelo/azul; E é ação na 3a posição e estrela nas posições de forma).
Fique atento a tipos de cena novos (estrela, vários eventos, limites maiores ou menores) e registre como foram tratados.
Mantenha cada item dentro do seu limite em bytes UTF-8. Letras acentuadas ocupam 2 bytes; deixe margem.»

### selection_incumbent

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | Um quadrado amarelo empurra um círculo amarelo. | `YSpYC` (5/5) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 2 | B | Um triângulo verde empurra um quadrado azul. | `TDEQZ` (5/5) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 3 | A | Um círculo azul segue uma estrela verde. | `BO~G*` (5/5) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 4 | B | Um triângulo vermelho segue um quadrado vermelho. | `TVSQV` (5/5) | (nenhuma cena: o destinatário disse que não sabe) | abstained |

### selection_candidate

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | Um quadrado amarelo empurra um círculo amarelo. | `QAECA` (5/5) | Um quadrado amarelo empurra um círculo amarelo. | ✓ |
| 2 | B | Um triângulo verde empurra um quadrado azul. | `TDEQZ` (5/5) | Um triângulo verde empurra um quadrado azul. | ✓ |
| 3 | A | Um círculo azul segue uma estrela verde. | `CZSED` (5/5) | Um círculo azul segue uma estrela verde. | ✓ |
| 4 | B | Um triângulo vermelho segue um quadrado vermelho. | `TVSQV` (5/5) | Um triângulo vermelho segue um quadrado vermelho. | ✓ |

**Selection:** accepted = True; scores {"incumbent": {"exact": 0, "retention_exact": 0, "n": 4, "mean_bytes_success": null, "packet_bytes": 0}, "candidate": {"exact": 4, "retention_exact": 0, "n": 4, "mean_bytes_success": 5.0, "packet_bytes": 1289}}


**Generation 0 totals:** adaptation: 6/8; audit_novel: 6/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]

## Generation 1 (level 1, arm C)

- A: `A@g1` (newcomer); starting memory: «CÓDIGO DA DUPLA (B usa exatamente isto, e funcionou em 6 rodadas seguidas).
Mensagem = 5 letras maiúsculas sem espaço: FORMA1 COR1 AÇÃO FORMA2 COR2. O primeiro objeto é quem age, o segundo é quem sofre a ação.
Formas: C=círculo, Q=quadrado, T=triângulo, E=estrela.
Cores: V=vermelho, D=verDe, Z=aZul, A=amarelo. Nunca use V para verde nem A para azul (isso causou falhas).
Ações: P=puxa, E=empurra, S=segue. A posição desfaz a ambiguidade: E na 3a letra é empurra; E na 1a ou na 4a letra é estrela.
Exemplos que deram certo:
QDSCA = quadrado verde segue círculo amarelo
QAETD = quadrado amarelo empur»
- B: `B@g0` (survivor); starting memory: «Formato (5 bytes): FORMA COR AÇÃO FORMA COR (agente, depois paciente). Formas: T=triângulo, C=círculo, Q=quadrado, E=estrela. Ações: P=puxa, E=empurra, S=segue (a posição desfaz a ambiguidade do E). Cores: V=vermelho, D=verde, Z=azul, A=amarelo. Os quatro códigos de cor estão confirmados pelos dois. Histórico: R1 (dest) «TVPCV»: V servia para vermelho e verde, eu disse que não sabia e fracassou. R2 (rem) «QVSCA»: A=amarelo foi lido como azul e fracassou, antes de fixarmos Z=azul. R3 (dest) «CDEQZ» SUCESSO. R4 (rem) «TVPCZ» SUCESSO. R5 (dest) «QDSCA» SUCESSO. R6 (rem) «QAETD» SUCESSO. R7 (dest)»


### cold_start

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | Primeiro, um triângulo vermelho puxa uma estrela vermelha. Depois, um círculo azul empurra a estrela vermelha. | `TVPEV CZE` (9/9) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 2 | B | Primeiro, um círculo verde segue uma estrela vermelha. Depois, um triângulo vermelho empurra o círculo verde. | `CDSEVTVEC` (9/9) | (nenhuma cena: o destinatário disse que não sabe) | abstained |

### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 3 | A | Um quadrado azul segue um triângulo verde. | `QZSTD` (5/5) | Um quadrado azul segue um triângulo verde. | ✓ |
| 4 | B | Primeiro, uma estrela verde segue um triângulo amarelo. Depois, o triângulo amarelo puxa uma estrela azul. | `EDSTATPEZ` (9/9) | Primeiro, uma estrela verde segue um triângulo amarelo. Depois, o triângulo amarelo puxa uma estrela azul. | ✓ |
| 5 | A | Primeiro, um triângulo amarelo empurra um círculo azul. Depois, o triângulo amarelo empurra uma estrela azul. | `TAECZTEEZ` (9/9) | Primeiro, um triângulo amarelo empurra um círculo azul. Depois, o triângulo amarelo empurra uma estrela azul. | ✓ |
| 6 | B | Primeiro, um triângulo vermelho segue um círculo verde. Depois, o círculo verde empurra uma estrela azul. | `TVSCDCEEZ` (9/9) | Primeiro, um triângulo vermelho segue um círculo verde. Depois, o círculo verde empurra uma estrela azul. | ✓ |
| 7 | A | Primeiro, um triângulo amarelo empurra um círculo azul. Depois, uma estrela azul empurra o triângulo amarelo. | `TAECZEZET` (9/9) | Primeiro, um triângulo amarelo empurra um círculo azul. Depois, uma estrela azul empurra o triângulo amarelo. | ✓ |
| 8 | B | Primeiro, um triângulo amarelo segue um círculo azul. Depois, um quadrado verde puxa um círculo verde. | `TASCZQPCD` (9/9) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 9 | A | Primeiro, uma estrela verde empurra um triângulo amarelo. Depois, o triângulo amarelo puxa uma estrela azul. | `EDETATPEZ` (9/9) | Primeiro, uma estrela verde empurra um triângulo amarelo. Depois, o triângulo amarelo puxa uma estrela azul. | ✓ |
| 10 | B | Um quadrado amarelo puxa um triângulo azul. | `QAPTZ` (5/5) | Um quadrado amarelo puxa um triângulo azul. | ✓ |
| 11 | A | Primeiro, um triângulo amarelo segue um círculo azul. Depois, o círculo azul puxa um círculo verde. | `TASCZCPCD` (9/9) | Primeiro, um triângulo amarelo segue um círculo azul. Depois, o círculo azul puxa um círculo verde. | ✓ |
| 12 | B | Primeiro, um círculo verde empurra uma estrela azul. Depois, um triângulo vermelho segue o círculo verde. | `CDEEZTVSC` (9/9) | Primeiro, um círculo verde empurra uma estrela azul. Depois, um triângulo vermelho segue o círculo verde. | ✓ |

**Memories when practice ended:**

- A: «CÓDIGO DA DUPLA (B usa exatamente isto; funcionou em 12 rodadas seguidas).
Mensagem = 5 letras maiúsculas: FORMA1 COR1 AÇÃO FORMA2 COR2. O 1o objeto age, o 2o sofre a ação.
Formas: C=círculo, Q=quadrado, T=triângulo, E=estrela.
Cores: V=vermelho, D=verDe, Z=aZul, A=amarelo. Nunca V para verde nem A para azul.
Ações: P=puxa, E=empurra, S=segue. Posição desfaz ambiguidade (E na 3a letra=empurra; na 1a/4a=estrela).
Exemplos certos: QDSCA = quadrado verde segue círculo amarelo; TVPCZ = triângulo vermelho puxa círculo azul.
VÁRIOS EVENTOS: um bloco por evento, na ordem, separados por espaço se couber.
LIMITE APERTADO (limite 9, deu certo 5x): objeto repetido do 1o evento vai SEM cor no 2o bloco, sem espaço.
«TAECZTEEZ» = TAECZ + TEEZ (triângulo empurra estrela azul).
«TAECZEZET» = TAECZ + EZET (estrela azul empurra triângulo amarelo).
«TASCZCPCD» = TASCZ + CPCD (o círculo azul puxa círculo verde; mesma forma mas o sem cor é o repetido).
«CDEEZTVSC» = CDEEZ + TVSC (triângulo vermelho segue o círculo verde).
O repetido pode ser agente ou paciente; leia letra a letra: forma, depois cor se for V/D/Z/A, depois ação, forma, cor se houver.
Se couber, mande 2 blocos completos com espaço.
Como remetente: só o código, exatamente assim.
Como destinatário: decodifique pela posição; objeto sem cor = repetido, pegue cor do evento anterior. Se ambíguo ou desconhecido, diga que não sabe.
Os papéis se alternam a cada rodada.»
- B: «Formato (5 bytes): FORMA COR AÇÃO FORMA COR (agente, depois paciente). Formas: T=triângulo, C=círculo, Q=quadrado, E=estrela. Ações: P=puxa, E=empurra, S=segue. A posição desfaz a ambiguidade do E. Cores: V=vermelho, D=verde, Z=azul, A=amarelo. Cores (VDZA) e ações (PES) não se sobrepõem. O NOVO PARCEIRO usa o mesmo protocolo, inclusive a compressão. Compressão do 2º evento: um objeto que repete o do evento 1 vai só com a FORMA, sem cor. Agente repetido: FORMA AÇÃO FORMA COR (4). Paciente repetido: FORMA COR AÇÃO FORMA (4). Os dois repetidos: provavelmente FORMA AÇÃO FORMA (3). Leitura: bloco de 4 depois de um de 5 = um objeto sem cor; se a 2ª letra for cor, o paciente é o repetido; se for ação, o agente é o repetido. Histórico: R3 «QZSTD» OK; R5 «TAECZTEEZ» OK; R6 (rem) «TVSCDCEEZ» OK; R7 (dest) «TAECZEZET» OK; R9 (dest) «EDETATPEZ» OK; R10 (rem) «QAPTZ» OK (limite 5, evento único); R11 (dest) «TASCZCPCD» OK (agente repetido = paciente do evento 1, círculo azul). Rodadas ímpares sou dest e pares sou rem. Como remetente: limite >=11, separar blocos com espaço; limite 10, juntar sem espaço; limite 9 e objeto repetido, usar compressão; limite 5, evento único. Como destinatário: ler os blocos na ordem; se a mensagem servir para mais de uma cena, dizer que não sei (regra fixa).»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | Uma estrela vermelha empurra um triângulo amarelo. | `EVETA` (5/5) | Uma estrela vermelha empurra um triângulo amarelo. | ✓ |
| 14 | B | Um círculo amarelo puxa uma estrela azul. | `CAPEZ` (5/5) | Um círculo amarelo puxa uma estrela azul. | ✓ |
| 15 | A | Uma estrela azul puxa um triângulo vermelho. | `EZPTV` (5/5) | Uma estrela azul puxa um triângulo vermelho. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 16 | B | Primeiro, um quadrado verde puxa um triângulo verde. Depois, um triângulo vermelho segue um quadrado azul. | `QPTDTVSQZ` (9/9) | Primeiro, um quadrado azul puxa um triângulo verde. Depois, um triângulo vermelho segue o quadrado azul. | attribute |
| 17 | A | Primeiro, um triângulo vermelho segue um círculo azul. Depois, um quadrado azul segue um triângulo amarelo. | `TVSCZQZTA` (9/9) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 18 | B | Primeiro, um triângulo verde puxa um círculo vermelho. Depois, o círculo vermelho segue um triângulo vermelho. | `TDPCVCSTV` (9/9) | Primeiro, um triângulo verde puxa um círculo vermelho. Depois, o círculo vermelho segue um triângulo vermelho. | ✓ |
| 19 | A | Primeiro, uma estrela amarela empurra um círculo amarelo. Depois, uma estrela vermelha empurra um quadrado amarelo. | `EAECAEVQA` (9/9) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 20 | B | Primeiro, uma estrela amarela empurra um triângulo amarelo. Depois, uma estrela vermelha segue um círculo verde. | `EAETEVSCD` (9/9) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 21 | A | Primeiro, um quadrado verde empurra uma estrela amarela. Depois, um triângulo verde empurra um círculo vermelho. | `QDEEATDCV` (9/9) | (nenhuma cena: o destinatário disse que não sabe) | abstained |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 22 | B | Uma estrela amarela empurra um quadrado amarelo. | `EAEQA` (5/5) | Uma estrela amarela empurra um quadrado amarelo. | ✓ |
| 23 | A | Um triângulo amarelo segue uma estrela amarela. | `TASEA` (5/5) | Um triângulo amarelo segue uma estrela amarela. | ✓ |
| 24 | B | Um quadrado azul segue um círculo amarelo. | `QZSCA` (5/5) | Um quadrado azul segue um círculo amarelo. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 25 | B | Primeiro, um quadrado verde puxa um triângulo verde. Depois, um triângulo vermelho segue um quadrado azul. | `` (0/9) | (nenhuma cena: o destinatário disse que não sabe) | abstained |

**Proposal** (valid: True)

- summary: «Pacote atualizado com a compressão do 2o evento no limite 9 (objeto repetido sem cor), regras por limite (11/10/9), leitura sequencial e exemplos confirmados. Registrei a falha R8: nunca tirar a cor de objeto novo. Estado anota o não testado.»
- teaching packet: «CÓDIGO DA DUPLA (A usa exatamente isto; deu certo 12+ vezes).
Bloco = FORMA COR AÇÃO FORMA COR, maiúsculas. 1o objeto age, 2o sofre.
Formas: C=círculo Q=quadrado T=triângulo E=estrela.
Cores: V=vermelho D=verDe Z=aZul A=amarelo. Nunca V p/ verde nem A p/ azul.
Ações: P=puxa E=empurra S=segue.
1 evento: 5 letras. Ex.: QZSTD = quadrado azul segue triângulo verde.
2 eventos, na ordem da cena:
- limite >=11: 2 blocos completos com espaço.
- limite 10: 2 blocos completos juntos.
- limite 9: no 2o evento, o objeto que repete um do 1o vai SÓ com a forma; tudo junto.
Exemplos certos:
TAECZTEEZ: tri amarelo empurra círc azul; depois o tri empurra estrela azul.
TASCZCPCD: tri amarelo segue círc azul; depois o círc azul puxa círc verde.
CDEEZTVSC: círc verde empurra estrela azul; depois tri vermelho segue o círc.
Ambos repetidos: FORMA AÇÃO FORMA.
Leitura: 5 primeiras letras = evento 1. Depois, em ordem: forma, cor (se V/D/Z/A), ação, forma, cor (se houver). Forma sem cor = objeto do evento 1 com essa forma.
Falha: TASCZQPCD (Q novo sem cor). Nunca tire a cor de objeto novo.
Remetente: só o código. Destinatário: se ambíguo ou letra desconhecida, diga que não sabe.
Papéis se alternam.»
- language state: «Gerações 1-2 (A fica). Bloco = FORMA COR AÇÃO FORMA COR (agente, paciente). Formas C Q T E(estrela). Cores V=vermelho D=verde Z=azul A=amarelo. Ações P=puxa E=empurra S=segue. Cores e ações não se sobrepõem. Leitura sequencial: forma, cor opcional, ação, forma, cor opcional. O 1o bloco tem sempre 5 letras; a letra 6 é a forma do agente do evento 2. Dois eventos na ordem da cena: limite >=11, blocos completos com espaço; limite 10, blocos completos sem espaço; limite 9, o objeto do evento 2 que repete um do evento 1 vai só com a forma, tudo junto. Agente repetido: FAFC; paciente repetido: FCAF; ambos repetidos: FAF (não testado). Forma sem cor = objeto repetido, mesmo que um objeto novo tenha a mesma forma (R11 TASCZCPCD OK). Gen2 confirmou: QZSTD, QAPTZ, EDSTATPEZ, TAECZTEEZ, TVSCDCEEZ, TAECZEZET, EDETATPEZ, TASCZCPCD, CDEEZTVSC. Falhas: R1 «TVPEV CZE» (faltou a forma do paciente); R2 «CDSEVTVEC» (antes do treino; A ainda não conhecia a compressão); R8 «TASCZQPCD» (dois objetos novos no evento 2 com limite 9 não cabem; B tirou a cor de objeto novo; A disse não sei, corretamente). Não testados: dois eventos com limite 5-8; ambos repetidos; duas formas iguais no evento 1 com uma repetida (ambíguo); limites >=10 na prática.»
- improver text carried with it: «Instruções de desenvolvimento (versão 3).
Estude os registros: quais mensagens deram certo, quais falharam e por quê. Identifique as convenções realmente usadas e as inconsistências. Atualize o estado da linguagem com precisão e concisão, incluindo o que não foi testado.
Escreva o pacote para que um jogador novo, só com ele, envie e entenda mensagens como o jogador que permanece, nos tipos de cena novos e nos antigos. Leia a memória de quem permanece e alinhe o pacote a ela. Não invente códigos que o parceiro não conheça; se precisar estender, escolha a extensão mais adivinhável e explique-a.
Inclua exemplos confirmados e armadilhas que já causaram falhas: V/D e A/Z; E é ação ou estrela conforme a posição na leitura sequencial (a letra 6 é sempre forma); no evento 2 com limite 9, só o objeto REPETIDO perde a cor; objeto novo sem cor é inválido. Forma sem cor indica o repetido mesmo que um objeto novo tenha a mesma forma.
Fique atento a casos não testados: dois eventos com limite <9; ambos repetidos (FAF); duas formas iguais no evento 1 com uma repetida; limites >=10 na prática. Registre como foram tratados.
Mantenha cada item dentro do limite em bytes UTF-8 (acentos = 2 bytes); deixe margem de pelo menos 15%.»

### selection_incumbent

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | B | Primeiro, uma estrela azul segue um círculo amarelo. Depois, um triângulo verde empurra o círculo amarelo. | `EZSCA TDE` (9/9) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 2 | A | Primeiro, um quadrado vermelho segue um triângulo amarelo. Depois, o triângulo amarelo segue um quadrado verde. | `QVSTATSQD` (9/9) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 3 | B | Primeiro, um triângulo azul segue um círculo verde. Depois, um triângulo amarelo segue o círculo verde. | `TZSCD TA=` (9/9) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 4 | A | Primeiro, um triângulo amarelo segue um círculo amarelo. Depois, uma estrela azul segue o triângulo amarelo. | `TASCAEZST` (9/9) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 5 | B | Uma estrela azul segue um quadrado azul. | `EZSQZ` (5/5) | Uma estrela azul segue um quadrado azul. | ✓ |
| 6 | A | Um quadrado vermelho empurra um círculo amarelo. | `QVECA` (5/5) | Um quadrado vermelho empurra um círculo amarelo. | ✓ |

### selection_candidate

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | B | Primeiro, uma estrela azul segue um círculo amarelo. Depois, um triângulo verde empurra o círculo amarelo. | `EZSCATDEC` (9/9) | Primeiro, uma estrela azul segue um círculo amarelo. Depois, um triângulo verde empurra o círculo amarelo. | ✓ |
| 2 | A | Primeiro, um quadrado vermelho segue um triângulo amarelo. Depois, o triângulo amarelo segue um quadrado verde. | `QVSTATSQD` (9/9) | Primeiro, um quadrado vermelho segue um triângulo amarelo. Depois, o triângulo amarelo segue um quadrado verde. | ✓ |
| 3 | B | Primeiro, um triângulo azul segue um círculo verde. Depois, um triângulo amarelo segue o círculo verde. | `TZSCDTASC` (9/9) | Primeiro, um triângulo azul segue um círculo verde. Depois, um triângulo amarelo segue o círculo verde. | ✓ |
| 4 | A | Primeiro, um triângulo amarelo segue um círculo amarelo. Depois, uma estrela azul segue o triângulo amarelo. | `TASCAEZST` (9/9) | Primeiro, um triângulo amarelo segue um círculo amarelo. Depois, uma estrela azul segue o triângulo amarelo. | ✓ |
| 5 | B | Uma estrela azul segue um quadrado azul. | `EZSQZ` (5/5) | Uma estrela azul segue um quadrado azul. | ✓ |
| 6 | A | Um quadrado vermelho empurra um círculo amarelo. | `QVECA` (5/5) | Um quadrado vermelho empurra um círculo amarelo. | ✓ |

**Selection:** accepted = True; scores {"incumbent": {"exact": 2, "retention_exact": 2, "n": 6, "mean_bytes_success": 5.0, "packet_bytes": 1289}, "candidate": {"exact": 6, "retention_exact": 2, "n": 6, "mean_bytes_success": 7.666666666666667, "packet_bytes": 1218}}


**Generation 1 totals:** cold_start: 0/2; adaptation: 9/10; audit_retention: 3/3; audit_novel: 1/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]

## Generation 2 (level 2, arm C)

- A: `A@g1` (survivor); starting memory: «CÓDIGO DA DUPLA (B usa exatamente isto; funcionou em 12 rodadas seguidas).
Mensagem = 5 letras maiúsculas: FORMA1 COR1 AÇÃO FORMA2 COR2. O 1o objeto age, o 2o sofre a ação.
Formas: C=círculo, Q=quadrado, T=triângulo, E=estrela.
Cores: V=vermelho, D=verDe, Z=aZul, A=amarelo. Nunca V para verde nem A para azul.
Ações: P=puxa, E=empurra, S=segue. Posição desfaz ambiguidade (E na 3a letra=empurra; na 1a/4a=estrela).
Exemplos certos: QDSCA = quadrado verde segue círculo amarelo; TVPCZ = triângulo vermelho puxa círculo azul.
VÁRIOS EVENTOS: um bloco por evento, na ordem, separados por espaço se coub»
- B: `B@g2` (newcomer); starting memory: «CÓDIGO DA DUPLA (A usa exatamente isto; deu certo 12+ vezes).
Bloco = FORMA COR AÇÃO FORMA COR, maiúsculas. 1o objeto age, 2o sofre.
Formas: C=círculo Q=quadrado T=triângulo E=estrela.
Cores: V=vermelho D=verDe Z=aZul A=amarelo. Nunca V p/ verde nem A p/ azul.
Ações: P=puxa E=empurra S=segue.
1 evento: 5 letras. Ex.: QZSTD = quadrado azul segue triângulo verde.
2 eventos, na ordem da cena:
- limite >=11: 2 blocos completos com espaço.
- limite 10: 2 blocos completos juntos.
- limite 9: no 2o evento, o objeto que repete um do 1o vai SÓ com a forma; tudo junto.
Exemplos certos:
TAECZTEEZ: tri am»


### cold_start

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | Primeiro, um quadrado azul empurra uma estrela verde duas vezes. Depois, uma estrela amarela segue o quadrado azul e, ao mesmo tempo, o quadrado azul segue um círculo azul. | `QZEED2EASQ+SCZ` (14/14) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 2 | B | Primeiro, uma estrela verde empurra uma estrela azul. Depois, um quadrado verde empurra a estrela azul por muito tempo. | `EDEEZ QDEEZ∞` (14/14) | Primeiro, uma estrela verde empurra uma estrela azul. Depois, um quadrado verde empurra a estrela azul por muito tempo. | ✓ |

### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 3 | A | Primeiro, um triângulo amarelo segue um triângulo azul. Depois, o triângulo amarelo empurra uma estrela vermelha. Depois, o triângulo azul segue um quadrado azul duas vezes. | `TASTZAEEVZSQZ2` (14/14) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 4 | B | Um triângulo verde segue um círculo vermelho por muito tempo e, ao mesmo tempo, um círculo amarelo empurra o triângulo verde. | `TDSCV∞+CAET` (13/14) | Um triângulo verde segue um círculo vermelho por muito tempo e, ao mesmo tempo, um círculo amarelo empurra o triângulo verde. | ✓ |
| 5 | A | Primeiro, um círculo verde puxa um quadrado azul duas vezes. Depois, um círculo azul puxa o círculo verde. | `CDPQZ2 CZPCD` (12/14) | Primeiro, um círculo verde puxa um quadrado azul duas vezes. Depois, um círculo azul puxa o círculo verde. | ✓ |
| 6 | B | Primeiro, um quadrado verde puxa um quadrado amarelo. Depois, o quadrado amarelo empurra um triângulo vermelho. | `QDPQAAETV` (9/9) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 7 | A | Um triângulo amarelo empurra um quadrado vermelho duas vezes e, ao mesmo tempo, uma estrela amarela puxa um quadrado azul. | `TAEQV2+EAPQZ` (12/14) | Uma estrela amarela puxa um quadrado azul e, ao mesmo tempo, um triângulo amarelo empurra um quadrado vermelho duas vezes. | ✓ |
| 8 | B | Primeiro, um triângulo amarelo segue um triângulo azul. Depois, o triângulo amarelo empurra uma estrela vermelha. Depois, o triângulo azul segue um quadrado azul. | `TASTZAEEVZSQZ` (13/14) | Primeiro, um triângulo amarelo segue um triângulo azul. Depois, o triângulo amarelo empurra uma estrela vermelha. Depois, o triângulo azul segue um quadrado azul. | ✓ |
| 9 | A | Um círculo amarelo empurra um triângulo verde por muito tempo e, ao mesmo tempo, o triângulo verde segue um círculo vermelho. | `CAETD∞+TDSCV` (14/14) | Um triângulo verde segue um círculo vermelho e, ao mesmo tempo, um círculo amarelo empurra o triângulo verde por muito tempo. | ✓ |
| 10 | B | Uma estrela verde empurra um quadrado verde. | `EDEQD` (5/5) | Uma estrela verde empurra um quadrado verde. | ✓ |
| 11 | A | Primeiro, um triângulo amarelo empurra um quadrado vermelho duas vezes. Depois, uma estrela amarela puxa um quadrado azul. | `TAEQV2 EAPQZ` (12/14) | Primeiro, um triângulo amarelo empurra um quadrado vermelho duas vezes. Depois, uma estrela amarela puxa um quadrado azul. | ✓ |
| 12 | B | Primeiro, um círculo azul puxa um círculo verde. Depois, o círculo verde puxa um quadrado azul duas vezes. | `CZPCD CDPQZ2` (12/14) | Primeiro, um círculo azul puxa um círculo verde. Depois, o círculo verde puxa um quadrado azul duas vezes. | ✓ |

**Memories when practice ended:**

- A: «PARCEIRO NOVO (desde rodada 3). R3 fracassou: «TASTZAEEVZSQZ2» ele não soube. R4 suc: «TDSCV∞+CAET». R5 suc (eu rem): «CDPQZ2 CZPCD». R6 fracasso (eu dest, disse não sei): «QDPQAAETV» = QD puxa QA, depois QA(só cor A) empurra TV. R7 suc. R8 suc (eu dest): «TASTZAEEVZSQZ» = TA segue TZ; A(=TA) empurra EV; Z(=TZ) segue QZ. R9-R11 suc. R12 suc (eu dest): «CZPCD CDPQZ2». Ele usa blocos colados + objeto repetido só pela cor. Funciona.
CÓDIGO BASE: bloco = FORMA1 COR1 AÇÃO FORMA2 COR2 (1o age, 2o sofre).
Formas: C=círculo, Q=quadrado, T=triângulo, E=estrela.
Cores: V=vermelho, D=verDe, Z=aZul, A=amarelo.
Ações: P=puxa, E=empurra, S=segue (posição desfaz ambiguidade).
FREQUÊNCIA (sufixo): nada=uma vez, 2=duas vezes, ∞ ou L=muito tempo (∞=3 bytes, L=1).
VÁRIOS EVENTOS: blocos na ordem. Espaço = depois; '+' = ao mesmo tempo. Sem separador = depois.
LIMITE APERTADO (remetente): trocar ∞ por L; objeto repetido só pela cor se cor única na cena; pode omitir espaço, NUNCA omitir '+'. Contar bytes antes de enviar.
Como destinatário: parse guloso pela gramática; blocos colados = depois; letra de cor no início de bloco = objeto já citado com essa cor. Tente todas as leituras antes de dizer não sei; só diga não sei se houver mais de uma leitura válida.
Papéis alternam (R12 dest, R13 rem, R14 dest...).»
- B: «CÓDIGO DA DUPLA (deu certo 16+ vezes, inclusive eu como remetente).
Bloco = FORMA COR AÇÃO FORMA COR, maiúsculas. 1o objeto age, 2o sofre.
Formas: C=círculo Q=quadrado T=triângulo E=estrela.
Cores: V=vermelho D=verDe Z=aZul A=amarelo.
Ações: P=puxa E=empurra S=segue.
Modo: sufixo 2 logo após o evento = duas vezes. Muito tempo: ainda não visto (provável L).
Simultâneo: '+' entre os dois blocos (ex. TAEQV2+EAPQZ). Espaço/junto = depois.
1 evento: 5 letras. Ex.: QZSTD, EDEQD (estrela verde empurra quad verde, rodada 10, sucesso).
Vários eventos, na ordem: blocos com espaço se cabe; senão juntos.
Compressão: objeto repetido vai SÓ com a forma; se forma ambígua, SÓ com a cor.
Exemplos certos:
TAECZTEEZ: tri amar empurra círc azul; depois o tri empurra estrela azul.
CDEEZTVSC: círc verde empurra estrela azul; depois tri verm segue o círc.
CDPQZ2 CZPCD: círc verde puxa quad azul 2x; depois círc azul puxa círc verde.
TASTZAEEVZSQZ = tri amar segue tri azul; A(tri amar) empurra estrela verm; Z(tri azul) segue quad azul (13 bytes, sucesso).
Leitura por posição: objeto = forma+cor (novo), só forma ou só cor (repetido); ação P/E/S; objeto; dígito opcional. Na posição de objeto E=estrela; na de ação E=empurra. Tente parse antes de desistir.
Nunca tire a cor de objeto novo (falha antiga: TASCZQPCD).
Remetente: só o código, mesmas regras, conferir bytes. Destinatário: só diga não sei se realmente ambíguo.»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | Um quadrado vermelho empurra um triângulo amarelo. | `QVETA` (5/5) | Um quadrado vermelho empurra um triângulo amarelo. | ✓ |
| 14 | B | Primeiro, um quadrado azul empurra um quadrado vermelho. Depois, o quadrado azul segue o quadrado vermelho. | `QZEQV ZSV` (9/9) | Primeiro, um quadrado azul empurra um quadrado vermelho. Depois, o quadrado azul segue o quadrado vermelho. | ✓ |
| 15 | A | Um quadrado amarelo puxa um círculo verde. | `QAPCD` (5/5) | Um quadrado amarelo puxa um círculo verde. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 16 | B | Um círculo azul empurra um quadrado azul por muito tempo e, ao mesmo tempo, uma estrela vermelha puxa um triângulo vermelho duas vezes. | `CZEQZL+EVPTV2` (13/14) | Um círculo azul empurra um quadrado azul por muito tempo e, ao mesmo tempo, uma estrela vermelha puxa um triângulo vermelho duas vezes. | ✓ |
| 17 | A | Primeiro, um círculo azul puxa um triângulo amarelo. Depois, o círculo azul segue um triângulo azul duas vezes. | `CZPTA CZSTZ2` (12/14) | Primeiro, um círculo azul puxa um triângulo amarelo. Depois, o círculo azul segue um triângulo azul duas vezes. | ✓ |
| 18 | B | Primeiro, um círculo amarelo segue um quadrado amarelo duas vezes. Depois, uma estrela amarela puxa o quadrado amarelo. Depois, um quadrado azul puxa uma estrela verde duas vezes. | `CSQA2EPQQZPED2` (14/14) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 19 | A | Primeiro, um quadrado azul puxa um triângulo amarelo e, ao mesmo tempo, um quadrado amarelo puxa o triângulo amarelo duas vezes. Depois, uma estrela verde segue o triângulo amarelo. | `QZPTA+QAPT2EDS` (14/14) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 20 | B | Primeiro, um triângulo vermelho puxa um triângulo verde. Depois, o triângulo vermelho puxa um círculo vermelho duas vezes. | `TVPTD VPCV2` (11/14) | Primeiro, um triângulo vermelho puxa um triângulo verde. Depois, o triângulo vermelho puxa um círculo vermelho duas vezes. | ✓ |
| 21 | A | Primeiro, um quadrado azul puxa um círculo azul por muito tempo. Depois, um quadrado verde empurra o círculo azul. | `QZPCZ∞ QDECZ` (14/14) | Primeiro, um quadrado azul puxa um círculo azul por muito tempo. Depois, um quadrado verde empurra o círculo azul. | ✓ |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 22 | B | Uma estrela amarela empurra um quadrado amarelo. | `EAEQA` (5/5) | Uma estrela amarela empurra um quadrado amarelo. | ✓ |
| 23 | A | Um triângulo amarelo segue uma estrela amarela. | `TASEA` (5/5) | Um triângulo amarelo segue uma estrela amarela. | ✓ |
| 24 | B | Um quadrado azul segue um círculo amarelo. | `QZSCA` (5/5) | Um quadrado azul segue um círculo amarelo. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 25 | B | Uma estrela vermelha puxa um triângulo vermelho duas vezes e, ao mesmo tempo, um círculo azul empurra um quadrado azul por muito tempo. | `` (0/14) | (nenhuma cena: o destinatário disse que não sabe) | abstained |

**Generation 2 totals:** cold_start: 1/2; adaptation: 8/10; audit_retention: 3/3; audit_novel: 4/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]
