# Transcript: 20261208-133540_C_pt-BR_s202_0-5_1-9_2-14_notesoff

## Generation 0 (level 0, arm C)

- A: `A@g0` (fresh); starting memory: «»
- B: `B@g0` (fresh); starting memory: «»


### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | Uma estrela verde empurra um círculo vermelho. | `EVeCR` (5/5) | Uma estrela verde empurra um círculo vermelho. | ✓ |
| 2 | B | Um círculo amarelo puxa um triângulo azul. | `CMpTA` (5/5) | Um círculo amarelo puxa um triângulo azul. | ✓ |
| 3 | A | Um quadrado verde empurra um quadrado azul. | `QVeQA` (5/5) | Um quadrado verde empurra um quadrado azul. | ✓ |
| 4 | B | Um círculo amarelo segue um quadrado azul. | `CMsQA` (5/5) | Um círculo amarelo segue um quadrado azul. | ✓ |
| 5 | A | Um quadrado amarelo puxa um triângulo azul. | `QMpTA` (5/5) | Um quadrado amarelo puxa um triângulo azul. | ✓ |
| 6 | B | Uma estrela amarela empurra um círculo vermelho. | `EMeCR` (5/5) | Uma estrela amarela empurra um círculo vermelho. | ✓ |
| 7 | A | Um círculo amarelo segue um quadrado vermelho. | `CMsQR` (5/5) | Um círculo amarelo segue um quadrado vermelho. | ✓ |
| 8 | B | Um quadrado verde empurra um círculo azul. | `QVeCA` (5/5) | Um quadrado verde empurra um círculo azul. | ✓ |

**Memories when practice ended:**

- A: «Código confirmado (sucesso R1-R8): 5 chars = FormaAgente CorAgente Ação FormaPaciente CorPaciente. Formas maiúsc: C=círculo Q=quadrado T=triângulo E=estrela. Cores maiúsc: R=vermelho A=azul V=verde M=amarelo. Ações minúsc: e=empurra p=puxa s=segue. Ex: EVeCR = estrela verde empurra círculo vermelho; CMpTA = círculo amarelo puxa triângulo azul; QVeQA; CMsQA; QMpTA; EMeCR (R6); CMsQR (R7); QVeCA = quadrado verde empurra círculo azul (R8 ok). Vários eventos: concatenar blocos de 5 na ordem (sem separador se limite apertado; blocos de 5 são decodificáveis). Limite até agora: 5 bytes por cena de 1 evento. Como destinatário, decodificar igual; se ambíguo/ilegível, dizer que não sei. Papéis: ímpar (R1,R3,R5,R7,R9) eu remetente; par (R2,R4,R6,R8) destinatário. R9 provavelmente remetente.»
- B: «Código combinado (rodadas 1 a 8, todas sucesso): formato [Forma][Cor][ação][Forma][Cor], 5 bytes. Formas: C=círculo, Q=quadrado, T=triângulo, E=estrela. Cores: R=vermelho, A=azul, V=verde, M=amarelo (todas confirmadas). Ações minúsculas: e=empurra, p=puxa, s=segue (todas confirmadas). Ex.: «EVeCR» = estrela verde empurra círculo vermelho; «CMpTA» = círculo amarelo puxa triângulo azul; «CMsQA» = círculo amarelo segue quadrado azul; «EMeCR» (r6, eu remetente); «CMsQR» (r7, eu destinatário); «QVeCA» = quadrado verde empurra círculo azul (r8, eu remetente). Papéis alternam: r9 provavelmente sou destinatário. Vários eventos: separar com ponto, se o limite permitir (ex.: «CMpTA.EVeCR»). Se o limite for menor que o necessário, tentar compactar; como destinatário, se a mensagem for ambígua ou ilegível, dizer que não consigo saber.»

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 9 | A | Um círculo amarelo empurra uma estrela azul. | `CMeEA` (5/5) | Um círculo amarelo empurra uma estrela azul. | ✓ |
| 10 | B | Um círculo vermelho empurra uma estrela vermelha. | `CReER` (5/5) | Um círculo vermelho empurra uma estrela vermelha. | ✓ |
| 11 | A | Um quadrado verde puxa um triângulo amarelo. | `QVpTM` (5/5) | Um quadrado verde puxa um triângulo amarelo. | ✓ |
| 12 | B | Um círculo vermelho empurra um quadrado verde. | `CReQV` (5/5) | Um círculo vermelho empurra um quadrado verde. | ✓ |
| 13 | A | Um triângulo amarelo empurra uma estrela azul. | `TMeEA` (5/5) | Um triângulo amarelo empurra uma estrela azul. | ✓ |
| 14 | B | Um triângulo vermelho puxa um círculo vermelho. | `TRpCR` (5/5) | Um triângulo vermelho puxa um círculo vermelho. | ✓ |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 15 | A | Um círculo vermelho empurra um quadrado vermelho. | `CReQR` (5/5) | Um círculo vermelho empurra um quadrado vermelho. | ✓ |
| 16 | B | Um círculo amarelo puxa um quadrado vermelho. | `CMpQR` (5/5) | Um círculo amarelo puxa um quadrado vermelho. | ✓ |
| 17 | A | Um círculo vermelho puxa um triângulo verde. | `CRpTV` (5/5) | Um círculo vermelho puxa um triângulo verde. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 18 | B | Um círculo amarelo empurra uma estrela azul. | `` (0/5) | (nenhuma cena: o destinatário disse que não sabe) | abstained |

**Proposal** (valid: True)

- summary: «Registrei o código posicional de 5 bytes que deu 8/8 sucessos e ensinei esse código ao novo jogador com exemplos reais. Resolvi a divergência sobre vários eventos adotando a regra de B, que fica na dupla: ponto se couber, concatenado se não couber. Avisei sobre E maiúsculo/e minúsculo e sobre não chutar.»
- teaching packet: «Código da dupla, usado com B: 8 de 8 acertos. Mensagem de 5 caracteres ASCII, 1 byte cada: [FormaAgente][CorAgente][ação][FormaPaciente][CorPaciente]. Formas em maiúscula: C=círculo, Q=quadrado, T=triângulo, E=estrela. Cores em maiúscula: R=vermelho, A=azul, V=verde, M=amarelo. Ações em minúscula: e=empurra, p=puxa, s=segue. A posição define o papel: o 1º e o 2º caracteres são o agente, o 3º é a ação, o 4º e o 5º são o paciente. O E maiúsculo é estrela; o e minúsculo é empurra. Exemplos já usados: EVeCR = estrela verde empurra círculo vermelho; CMpTA = círculo amarelo puxa triângulo azul; QVeQA = quadrado verde empurra quadrado azul; CMsQA = círculo amarelo segue quadrado azul; EMeCR = estrela amarela empurra círculo vermelho; QVeCA = quadrado verde empurra círculo azul. Cenas com vários eventos: um bloco de 5 por evento, na ordem da cena, separados por ponto se o limite permitir (CMpTA.EVeCR). Se o limite não permitir, junte os blocos sem separador, porque cada bloco tem 5 caracteres. Como remetente, use sempre esse código, sem texto extra. Como destinatário, decodifique pela posição. Se a mensagem não segue o formato ou é ambígua, diga que não dá para determinar a cena. Não chute. Os papéis costumam alternar, mas confira a cada rodada.»
- language state: «Geração 1 (A+B), 8/8 sucessos, todas as cenas com 1 evento e limite de 5 bytes. Código posicional de 5 caracteres ASCII: FormaAgente CorAgente Ação FormaPaciente CorPaciente. Formas (maiúsc.): C=círculo Q=quadrado T=triângulo E=estrela. Cores (maiúsc.): R=vermelho A=azul V=verde M=amarelo. Ações (minúsc.): e=empurra p=puxa s=segue. Todos os símbolos foram confirmados em uso. Exemplos: EVeCR, CMpTA, QVeQA, CMsQA, QMpTA, EMeCR, CMsQR, QVeCA. Divergência ainda não testada sobre cenas com vários eventos: B separa blocos com ponto (CMpTA.EVeCR) se o limite permitir; A concatenava sem separador. Proposta: usar ponto quando couber; blocos de 5 sem separador também são decodificáveis. Os papéis alternaram (A nas rodadas ímpares, B nas pares), mas isso não é garantido.»
- improver text carried with it: «Estude os registros desta geração: quais mensagens deram certo, quais falharam e por quê, e o que os jogadores escreveram um para o outro. Identifique as convenções que os jogadores realmente usaram, e onde foram inconsistentes ou falharam. Atualize o estado da linguagem para que ele registre as convenções estabelecidas com precisão e concisão. Escreva o pacote de ensino de modo que um novo jogador que nunca jogou consiga, só com o pacote, enviar e entender mensagens do jeito que os jogadores atuais fazem, para os tipos de cena introduzidos mais recentemente e para os das gerações anteriores. Mantenha o pacote compatível com a memória do jogador que permanece, porque ele não muda de convenção. Se surgirem cenas novas (vários eventos, limites menores, novos atributos), registre como foram codificadas e se funcionaram. Mantenha cada item dentro do seu limite em bytes UTF-8: acentos ocupam 2 bytes.»

### selection_incumbent

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | Uma estrela vermelha puxa um círculo azul. | `VEPAC` (5/5) | Uma estrela verde puxa um círculo azul. | attribute |
| 2 | B | Um quadrado verde puxa uma estrela vermelha. | `QVpER` (5/5) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 3 | A | Um círculo amarelo segue um quadrado amarelo. | `YCsYQ` (5/5) | Um círculo amarelo segue um quadrado amarelo. | ✓ |
| 4 | B | Um quadrado vermelho puxa uma estrela verde. | `QRpEV` (5/5) | (nenhuma cena: o destinatário disse que não sabe) | abstained |

### selection_candidate

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | Uma estrela vermelha puxa um círculo azul. | `ERpCA` (5/5) | Uma estrela vermelha puxa um círculo azul. | ✓ |
| 2 | B | Um quadrado verde puxa uma estrela vermelha. | `QVpER` (5/5) | Um quadrado verde puxa uma estrela vermelha. | ✓ |
| 3 | A | Um círculo amarelo segue um quadrado amarelo. | `CMsQM` (5/5) | Um círculo amarelo segue um quadrado amarelo. | ✓ |
| 4 | B | Um quadrado vermelho puxa uma estrela verde. | `QRpEV` (5/5) | Um quadrado vermelho puxa uma estrela verde. | ✓ |

**Selection:** accepted = True; scores {"incumbent": {"exact": 1, "retention_exact": 0, "n": 4, "mean_bytes_success": 5.0, "packet_bytes": 0}, "candidate": {"exact": 4, "retention_exact": 0, "n": 4, "mean_bytes_success": 5.0, "packet_bytes": 1303}}


**Generation 0 totals:** adaptation: 8/8; audit_novel: 6/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]

## Generation 1 (level 1, arm C)

- A: `A@g1` (newcomer); starting memory: «Código da dupla, usado com B: 8 de 8 acertos. Mensagem de 5 caracteres ASCII, 1 byte cada: [FormaAgente][CorAgente][ação][FormaPaciente][CorPaciente]. Formas em maiúscula: C=círculo, Q=quadrado, T=triângulo, E=estrela. Cores em maiúscula: R=vermelho, A=azul, V=verde, M=amarelo. Ações em minúscula: e=empurra, p=puxa, s=segue. A posição define o papel: o 1º e o 2º caracteres são o agente, o 3º é a ação, o 4º e o 5º são o paciente. O E maiúsculo é estrela; o e minúsculo é empurra. Exemplos já usados: EVeCR = estrela verde empurra círculo vermelho; CMpTA = círculo amarelo puxa triângulo azul; QVeQ»
- B: `B@g0` (survivor); starting memory: «Código combinado (rodadas 1 a 8, todas sucesso): formato [Forma][Cor][ação][Forma][Cor], 5 bytes. Formas: C=círculo, Q=quadrado, T=triângulo, E=estrela. Cores: R=vermelho, A=azul, V=verde, M=amarelo (todas confirmadas). Ações minúsculas: e=empurra, p=puxa, s=segue (todas confirmadas). Ex.: «EVeCR» = estrela verde empurra círculo vermelho; «CMpTA» = círculo amarelo puxa triângulo azul; «CMsQA» = círculo amarelo segue quadrado azul; «EMeCR» (r6, eu remetente); «CMsQR» (r7, eu destinatário); «QVeCA» = quadrado verde empurra círculo azul (r8, eu remetente). Papéis alternam: r9 provavelmente sou de»


### cold_start

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | Primeiro, um quadrado amarelo empurra uma estrela amarela. Depois, um triângulo vermelho puxa o quadrado amarelo. | `QMeEMTRpQ` (9/9) | Primeiro, um quadrado amarelo empurra uma estrela amarela. Depois, um triângulo vermelho puxa o quadrado amarelo. | ✓ |
| 2 | B | Primeiro, uma estrela azul segue uma estrela vermelha. Depois, um triângulo amarelo empurra um quadrado azul. | `EAsERTMQA` (9/9) | (nenhuma cena: o destinatário disse que não sabe) | abstained |

### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 3 | A | Um triângulo verde puxa uma estrela azul. | `TVpEA` (5/5) | Um triângulo verde puxa uma estrela azul. | ✓ |
| 4 | B | Primeiro, uma estrela amarela segue um triângulo amarelo. Depois, uma estrela azul empurra a estrela amarela. | `EMsTMEAeE` (9/9) | Primeiro, uma estrela amarela segue um triângulo amarelo. Depois, uma estrela azul empurra a estrela amarela. | ✓ |
| 5 | A | Um círculo verde empurra um quadrado verde. | `CVeQV` (5/5) | Um círculo verde empurra um quadrado verde. | ✓ |
| 6 | B | Primeiro, um quadrado vermelho segue um círculo amarelo. Depois, o círculo amarelo empurra uma estrela azul. | `QRsCMCeEA` (9/9) | Primeiro, um quadrado vermelho segue um círculo amarelo. Depois, o círculo amarelo empurra uma estrela azul. | ✓ |
| 7 | A | Primeiro, um círculo verde puxa uma estrela amarela. Depois, uma estrela vermelha puxa o círculo verde. | `CVpEMERpC` (9/9) | Primeiro, um círculo verde puxa uma estrela amarela. Depois, uma estrela vermelha puxa o círculo verde. | ✓ |
| 8 | B | Primeiro, um triângulo vermelho segue um círculo verde. Depois, um quadrado vermelho puxa uma estrela amarela. | `TRsCVQpEM` (9/9) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 9 | A | Primeiro, um círculo verde empurra uma estrela amarela. Depois, uma estrela vermelha puxa o círculo verde. | `CVeEMERpC` (9/9) | Primeiro, um círculo verde empurra uma estrela amarela. Depois, uma estrela vermelha puxa o círculo verde. | ✓ |
| 10 | B | Primeiro, um triângulo vermelho segue um círculo verde. Depois, um quadrado vermelho puxa o triângulo vermelho. | `TRsCVQRpT` (9/9) | Primeiro, um triângulo vermelho segue um círculo verde. Depois, um quadrado vermelho puxa o triângulo vermelho. | ✓ |
| 11 | A | Primeiro, um círculo amarelo segue um quadrado vermelho. Depois, o círculo amarelo empurra uma estrela azul. | `CMsQRCeEA` (9/9) | Primeiro, um círculo amarelo segue um quadrado vermelho. Depois, o círculo amarelo empurra uma estrela azul. | ✓ |
| 12 | B | Primeiro, uma estrela azul empurra uma estrela amarela. Depois, a estrela amarela segue um triângulo amarelo. | `EAeEMMsTM` (9/9) | Primeiro, uma estrela azul empurra uma estrela amarela. Depois, a estrela amarela segue um triângulo amarelo. | ✓ |

**Memories when practice ended:**

- A: «Código da dupla, usado com B. Bloco de 5 caracteres ASCII: [FormaAgente][CorAgente][ação][FormaPaciente][CorPaciente]. Formas maiúsculas: C=círculo, Q=quadrado, T=triângulo, E=estrela. Cores maiúsculas: R=vermelho, A=azul, V=verde, M=amarelo. Ações minúsculas: e=empurra, p=puxa, s=segue (E maiúsculo=estrela). Ex: EVeCR = estrela verde empurra círculo vermelho. Duas cenas: um bloco por evento, na ordem, com ponto se couber (CMpTA.EVeCR); senão junte sem separador. COMPRESSÃO (limite 9), no 2º evento: (a) forma sem cor, forma de objeto do 1º evento = esse objeto repetido (R10: TRsCVQRpT = TR segue CV; depois QR puxa o mesmo TR. R11: CMsQRCeEA). (b) forma sem cor que NÃO apareceu no 1º = cor igual à do objeto na MESMA POSIÇÃO do 1º evento (R8: TRsCVQpEM = TR segue CV; depois QR puxa EM). (c) cor sem forma = objeto do 1º evento com essa cor (R12 sucesso: EAeEMMsTM = EA empurra EM; depois o mesmo EM segue TM). Como destinatário, aplique as regras e responda; só diga que não sabe se realmente não der para decodificar. Como remetente, use o código; comprima só se o limite exigir, preferindo (a)/(c), e (b) quando necessário. Sem texto extra. Papéis costumam alternar, mas confira. Todas as rodadas recentes com sucesso.»
- B: «Código (parceiro novo usa o mesmo; r3-r7,r9 sucesso, r8 fracasso): formato [Forma][Cor][ação][Forma][Cor], 5 bytes. Formas: C=círculo, Q=quadrado, T=triângulo, E=estrela. Cores: R=vermelho, A=azul, V=verde, M=amarelo. Ações minúsculas: e=empurra, p=puxa, s=segue. Ex.: «EVeCR» = estrela verde empurra círculo vermelho. Dois eventos na ordem: com ponto se couber (ex.: «CMpTA.EVeCR», 11 bytes); limite 10: juntar sem ponto (5+5). Limite 9: objeto repetido aparece só como forma sem cor no 2º evento, referindo ao objeto já citado. Ex.: «EMsTMEAeE» = estrela amarela segue triângulo amarelo; depois estrela azul empurra a mesma estrela. «CVpEMERpC» (r7), «CVeEMERpC» (r9, eu destinatário) sucessos. Ao decodificar: após 5 chars do 1º evento, ler 2º: Forma(+Cor opcional)+ação+Forma(+Cor opcional). Forma sem cor = objeto anterior dessa forma. Se ambígua, usar cor completa. R8 (eu remetente, limite 9): cena com 4 objetos distintos, enviei «TRsCVQpEM» omitindo cor do Q sem antecedente: destinatário disse não sei. LIÇÃO: limite 9 sem objeto repetido não cabe; omitir cor sem antecedente não funciona. Se acontecer de novo, enviar algo mesmo assim; observar se o parceiro inventa convenção nova e adotá-la. Papéis alternam: r9 fui destinatário, r10 provavelmente remetente. Como destinatário, se ambígua ou ilegível, dizer que não consigo saber. Sempre checar bytes antes de enviar.»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | Um círculo amarelo puxa um quadrado azul. | `CMpQA` (5/5) | Um círculo amarelo puxa um quadrado azul. | ✓ |
| 14 | B | Um quadrado amarelo segue um triângulo vermelho. | `QMsTR` (5/5) | Um quadrado amarelo segue um triângulo vermelho. | ✓ |
| 15 | A | Um círculo verde puxa um quadrado amarelo. | `CVpQM` (5/5) | Um círculo verde puxa um quadrado amarelo. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 16 | B | Primeiro, um quadrado verde segue um triângulo verde. Depois, o quadrado verde segue um triângulo vermelho. | `QVsTVQsTR` (9/9) | Primeiro, um quadrado verde segue um triângulo verde. Depois, o quadrado verde segue um triângulo vermelho. | ✓ |
| 17 | A | Primeiro, um quadrado verde segue um círculo amarelo. Depois, uma estrela azul empurra o quadrado verde. | `QVsCMEAeQ` (9/9) | Primeiro, um quadrado verde segue um círculo amarelo. Depois, uma estrela azul empurra o quadrado verde. | ✓ |
| 18 | B | Primeiro, um triângulo azul empurra um triângulo vermelho. Depois, o triângulo vermelho puxa uma estrela amarela. | `TAeTRRpEM` (9/9) | Primeiro, um triângulo azul empurra um triângulo vermelho. Depois, o triângulo vermelho puxa uma estrela amarela. | ✓ |
| 19 | A | Primeiro, um círculo vermelho empurra um triângulo verde. Depois, o triângulo verde empurra uma estrela vermelha. | `CReTVTeER` (9/9) | Primeiro, um círculo vermelho empurra um triângulo verde. Depois, o triângulo verde empurra uma estrela vermelha. | ✓ |
| 20 | B | Primeiro, um círculo vermelho puxa um triângulo amarelo. Depois, um círculo azul empurra o triângulo amarelo. | `CRpTMCAeT` (9/9) | Primeiro, um círculo vermelho puxa um triângulo amarelo. Depois, um círculo azul empurra o triângulo amarelo. | ✓ |
| 21 | A | Primeiro, uma estrela amarela puxa uma estrela azul. Depois, um círculo vermelho segue um quadrado amarelo. | `EMpACRsQM` (9/9) | (nenhuma cena: o destinatário disse que não sabe) | abstained |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 22 | B | Um círculo vermelho empurra um quadrado vermelho. | `CReQR` (5/5) | Um círculo vermelho empurra um quadrado vermelho. | ✓ |
| 23 | A | Um círculo amarelo puxa um quadrado vermelho. | `CMpQR` (5/5) | Um círculo amarelo puxa um quadrado vermelho. | ✓ |
| 24 | B | Um círculo vermelho puxa um triângulo verde. | `CRpTV` (5/5) | Um círculo vermelho puxa um triângulo verde. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 25 | B | Primeiro, um quadrado verde segue um triângulo verde. Depois, o quadrado verde segue um triângulo vermelho. | `` (0/9) | (nenhuma cena: o destinatário disse que não sabe) | abstained |

**Proposal** (valid: True)

- summary: «O pacote agora ensina a compressao do limite 9 que A usa, com as regras (a) forma repetida, (c) cor sozinha e (b) cor na mesma posicao, e explica como decodificar. Sem acentos, para economizar bytes. Registrei as falhas de R2 e R8 e o caso de 4 objetos distintos, que continua sem solucao.»
- teaching packet: «Codigo da dupla (A usa igual). Bloco de 5 chars ASCII: [FormaAgente][CorAgente][acao][FormaPaciente][CorPaciente]. Formas MAIUSC: C=circulo Q=quadrado T=triangulo E=estrela. Cores MAIUSC: R=vermelho A=azul V=verde M=amarelo. Acoes minusc: e=empurra p=puxa s=segue (E maiusc=estrela). Ex: EVeCR = estrela verde empurra circulo vermelho.
Dois eventos, na ordem. Limite>=11: CMpTA.EVeCR. Limite 10: CMpTAEVeCR.
Limite 9: 1o evento completo (5 chars) e 2o em 4 chars:
(a) objeto do 1o evento repetido = so a forma. TRsCVQRpT = TR segue CV; depois QR puxa o mesmo TR. CMsQRCeEA = CM segue QR; depois o CM empurra EA.
(c) se a forma aparece 2 vezes no 1o evento, use so a cor: EAeEMMsTM = EA empurra EM; depois o EM segue TM.
(b) forma sem cor que NAO esta no 1o evento = mesma cor do objeto na mesma posicao (agente ou paciente) do 1o evento. TRsCVQpEM = TR segue CV; depois QR puxa EM.
Decodificar o resto apos 5 chars: forma (C Q T E) seguida ou nao de cor; cor sozinha = objeto do 1o evento com essa cor; forma sem cor: se existe no 1o evento = esse objeto, senao regra (b).
Remetente: comprima so se o limite exigir; prefira (a)/(c); use (b) se a cor bater. Se nenhuma regra couber, envie o melhor possivel. Conte os bytes. Sem texto extra.
Destinatario: se nao der para decodificar, diga que nao sabe; nao chute.
Papeis costumam alternar; confira a cada rodada.»
- language state: «Ger.1 (A+B): 8/8, 1 evento, limite 5. Ger.2 (A+B): 10/12, cenas de 1 e 2 eventos, limites 5 e 9. Bloco ASCII: FormaAg CorAg acao FormaPac CorPac. Formas: C Q T E. Cores: R=verm A=azul V=verde M=amar. Acoes minusc: e p s. 2 eventos: com ponto se limite>=11; juntos se 10. Limite 9: 1o evento completo e 2o em 4 chars. (a) objeto repetido = so a forma (QMeEMTRpQ, EMsTMEAeE, QRsCMCeEA, CVpEMERpC, CVeEMERpC, TRsCVQRpT, CMsQRCeEA: todos sucesso). (c) cor sem forma = objeto do 1o evento com essa cor; serve quando a forma se repete no 1o evento (EAeEMMsTM: sucesso). (b) regra de A, criada apos R8: forma sem cor ausente do 1o evento = cor do objeto na mesma posicao (agente/paciente) do 1o evento. R8 TRsCVQpEM falhou porque A ainda nao tinha a regra; (b) ainda nao foi testada com sucesso. A parse e inequivoca porque letras de forma e de cor sao disjuntas. Falha sem solucao: 4 objetos distintos sem cor coincidente na mesma posicao (R2 EAsERTMQA, B inventou e A nao entendeu). Ainda nao ha convencao para esse caso.»
- improver text carried with it: «Estude os registros desta geracao: quais mensagens deram certo, quais falharam e por que, e o que os jogadores escreveram um para o outro. Identifique as convencoes realmente usadas e onde houve inconsistencia ou falha. Atualize o estado da linguagem com precisao e concisao. Escreva o pacote de ensino para que um jogador novo, so com ele, consiga enviar e entender mensagens como os jogadores atuais, nos tipos de cena recentes e nos antigos. Mantenha o pacote compativel com a memoria do jogador que permanece, porque ele nao muda de convencao. Verifique em especial se a regra (b) funcionou na pratica e se surgiu alguma convencao do jogador que fica para limite 9 com 4 objetos distintos sem cor coincidente. Se surgiu, ensine-a. Se surgirem cenas novas (mais eventos, limites menores, novos atributos), registre como foram codificadas e se funcionaram. Respeite os limites em bytes UTF-8 (acentos ocupam 2 bytes); evitar acentos ajuda.»

### selection_incumbent

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | B | Primeiro, um círculo amarelo segue uma estrela azul. Depois, o círculo amarelo segue um quadrado vermelho. | `CMsEA.sQR` (9/9) | Primeiro, um círculo amarelo segue uma estrela azul. Depois, o círculo amarelo segue um quadrado vermelho. | ✓ |
| 2 | A | Primeiro, uma estrela verde puxa uma estrela amarela. Depois, um círculo azul puxa um círculo amarelo. | `EVpEMCApC` (9/9) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 3 | B | Primeiro, um triângulo amarelo puxa uma estrela amarela. Depois, um triângulo verde segue um triângulo vermelho. | `TMpEMVsTR` (9/9) | Primeiro, um triângulo amarelo puxa uma estrela amarela. Depois, um triângulo verde segue um triângulo vermelho. | ✓ |
| 4 | A | Primeiro, um círculo amarelo empurra um quadrado amarelo. Depois, o círculo amarelo puxa um círculo azul. | `CMeQMCpCA` (9/9) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 5 | B | Uma estrela vermelha segue um triângulo vermelho. | `ERsTR` (5/5) | Uma estrela vermelha segue um triângulo vermelho. | ✓ |
| 6 | A | Uma estrela vermelha empurra um triângulo verde. | `EReTV` (5/5) | Uma estrela vermelha empurra um triângulo verde. | ✓ |

### selection_candidate

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | B | Primeiro, um círculo amarelo segue uma estrela azul. Depois, o círculo amarelo segue um quadrado vermelho. | `CMsEACsQR` (9/9) | Primeiro, um círculo amarelo segue uma estrela azul. Depois, o círculo amarelo segue um quadrado vermelho. | ✓ |
| 2 | A | Primeiro, uma estrela verde puxa uma estrela amarela. Depois, um círculo azul puxa um círculo amarelo. | `EVpEMCApC` (9/9) | Primeiro, uma estrela verde puxa uma estrela amarela. Depois, um círculo azul puxa um círculo amarelo. | ✓ |
| 3 | B | Primeiro, um triângulo amarelo puxa uma estrela amarela. Depois, um triângulo verde segue um triângulo vermelho. | `TMpEMTVsR` (9/9) | Primeiro, um triângulo amarelo puxa uma estrela amarela. Depois, um triângulo verde segue uma estrela vermelha. | attribute |
| 4 | A | Primeiro, um círculo amarelo empurra um quadrado amarelo. Depois, o círculo amarelo puxa um círculo azul. | `CMeQMCpCA` (9/9) | Primeiro, um círculo amarelo empurra um quadrado amarelo. Depois, o círculo amarelo puxa um círculo azul. | ✓ |
| 5 | B | Uma estrela vermelha segue um triângulo vermelho. | `ERsTR` (5/5) | Uma estrela vermelha segue um triângulo vermelho. | ✓ |
| 6 | A | Uma estrela vermelha empurra um triângulo verde. | `EReTV` (5/5) | Uma estrela vermelha empurra um triângulo verde. | ✓ |

**Selection:** accepted = True; scores {"incumbent": {"exact": 4, "retention_exact": 2, "n": 6, "mean_bytes_success": 7.0, "packet_bytes": 1303}, "candidate": {"exact": 5, "retention_exact": 2, "n": 6, "mean_bytes_success": 7.4, "packet_bytes": 1361}}


**Generation 1 totals:** cold_start: 1/2; adaptation: 9/10; audit_retention: 3/3; audit_novel: 5/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]

## Generation 2 (level 2, arm C)

- A: `A@g1` (survivor); starting memory: «Código da dupla, usado com B. Bloco de 5 caracteres ASCII: [FormaAgente][CorAgente][ação][FormaPaciente][CorPaciente]. Formas maiúsculas: C=círculo, Q=quadrado, T=triângulo, E=estrela. Cores maiúsculas: R=vermelho, A=azul, V=verde, M=amarelo. Ações minúsculas: e=empurra, p=puxa, s=segue (E maiúsculo=estrela). Ex: EVeCR = estrela verde empurra círculo vermelho. Duas cenas: um bloco por evento, na ordem, com ponto se couber (CMpTA.EVeCR); senão junte sem separador. COMPRESSÃO (limite 9), no 2º evento: (a) forma sem cor, forma de objeto do 1º evento = esse objeto repetido (R10: TRsCVQRpT = TR seg»
- B: `B@g2` (newcomer); starting memory: «Codigo da dupla (A usa igual). Bloco de 5 chars ASCII: [FormaAgente][CorAgente][acao][FormaPaciente][CorPaciente]. Formas MAIUSC: C=circulo Q=quadrado T=triangulo E=estrela. Cores MAIUSC: R=vermelho A=azul V=verde M=amarelo. Acoes minusc: e=empurra p=puxa s=segue (E maiusc=estrela). Ex: EVeCR = estrela verde empurra circulo vermelho.
Dois eventos, na ordem. Limite>=11: CMpTA.EVeCR. Limite 10: CMpTAEVeCR.
Limite 9: 1o evento completo (5 chars) e 2o em 4 chars:
(a) objeto do 1o evento repetido = so a forma. TRsCVQRpT = TR segue CV; depois QR puxa o mesmo TR. CMsQRCeEA = CM segue QR; depois o CM »


### cold_start

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | Um triângulo amarelo empurra um círculo verde duas vezes e, ao mesmo tempo, o triângulo amarelo segue um quadrado vermelho duas vezes. | `TMeCV2=TMsQR2` (13/14) | Um triângulo amarelo segue um quadrado vermelho duas vezes e, ao mesmo tempo, o triângulo amarelo empurra um círculo verde duas vezes. | ✓ |
| 2 | B | Primeiro, uma estrela verde segue um quadrado verde duas vezes. Depois, uma estrela vermelha puxa um círculo azul por muito tempo e, ao mesmo tempo, um triângulo verde segue um quadrado amarelo. | `EVsQVERpCATsQM` (14/14) | Primeiro, uma estrela verde segue um quadrado verde. Depois, uma estrela vermelha puxa um círculo azul. Depois, um triângulo verde segue um quadrado amarelo. | modifier |

### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 3 | A | Primeiro, um triângulo azul segue um quadrado vermelho por muito tempo. Depois, um círculo vermelho puxa uma estrela amarela. Depois, o triângulo azul segue um círculo amarelo. | `TASQRCRpEMTsCM` (14/14) | Primeiro, um triângulo azul segue um quadrado vermelho. Depois, um círculo vermelho puxa uma estrela amarela. Depois, o triângulo azul segue um círculo amarelo. | modifier |
| 4 | B | Primeiro, uma estrela azul empurra um quadrado vermelho e, ao mesmo tempo, um quadrado amarelo empurra um círculo verde duas vezes. Depois, o quadrado amarelo puxa um círculo amarelo. | `EAeQR=QMeCV2MpC` (15/14) | — | budget_violation |
| 5 | A | Um círculo amarelo segue um quadrado verde. | `CMsQV` (5/5) | Um círculo amarelo segue um quadrado verde. | ✓ |
| 6 | B | Primeiro, um círculo vermelho puxa uma estrela amarela. Depois, um triângulo azul segue um quadrado vermelho por muito tempo. Depois, o triângulo azul segue um círculo amarelo. | `CRpEMTAsQRLsCM` (14/14) | Primeiro, um círculo vermelho puxa uma estrela amarela. Depois, um triângulo azul segue um quadrado vermelho por muito tempo. Depois, o triângulo azul segue um círculo amarelo. | ✓ |
| 7 | A | Primeiro, um quadrado verde empurra um círculo amarelo por muito tempo e, ao mesmo tempo, um círculo vermelho segue um círculo azul duas vezes. Depois, um triângulo verde segue um quadrado amarelo. | `QVeCML=CRsCA2` (13/14) | Um quadrado verde empurra um círculo amarelo por muito tempo e, ao mesmo tempo, um círculo vermelho segue um círculo azul duas vezes. | wrong_event_count |
| 8 | B | Primeiro, uma estrela azul empurra um quadrado vermelho e, ao mesmo tempo, um quadrado amarelo empurra um círculo verde por muito tempo. Depois, o quadrado amarelo puxa um círculo amarelo. | `EAeQR=MeCVLpCM` (14/14) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 9 | A | Primeiro, um círculo verde empurra um triângulo amarelo duas vezes. Depois, um círculo vermelho empurra um quadrado amarelo. Depois, uma estrela amarela empurra um quadrado verde. | `CVeTM2CReQEMQV` (14/14) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 10 | B | Primeiro, um quadrado verde empurra um círculo amarelo por muito tempo. Depois, um círculo vermelho segue um círculo azul duas vezes. Depois, um triângulo verde segue um quadrado amarelo. | `QVeCMLCRsA2TQM` (14/14) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 11 | A | Primeiro, um círculo verde empurra um triângulo amarelo. Depois, um círculo vermelho empurra um quadrado amarelo duas vezes. Depois, uma estrela amarela empurra um quadrado verde. | `CVeTMCRQM2EMQV` (14/14) | Primeiro, um círculo verde empurra um triângulo amarelo. Depois, um círculo vermelho empurra um quadrado amarelo duas vezes. Depois, uma estrela amarela empurra um quadrado verde. | ✓ |
| 12 | B | Primeiro, um quadrado vermelho empurra um círculo verde. Depois, o quadrado vermelho empurra uma estrela verde. | `QReCVeEV` (8/9) | Primeiro, um quadrado vermelho empurra um círculo verde. Depois, o quadrado vermelho empurra uma estrela verde. | ✓ |

**Memories when practice ended:**

- A: «Código (parceiro novo entendeu R3,R5,R6). Bloco: [FormaAg][CorAg][ação][FormaPac][CorPac]. Formas maiúsc: C=círculo Q=quadrado T=triângulo E=estrela. Cores maiúsc: R=vermelho A=azul V=verde M=amarelo. Ações minúsc: e=empurra p=puxa s=segue. Ex: EVeCR. Eventos na ordem, concatenados sem separador. COMPRESSÃO: (a) forma sem cor, já vista = mesmo objeto. (b) forma sem cor nova = cor do objeto na mesma posição do 1º evento. (c) cor sem forma = objeto anterior com essa cor. (c2) R8: parceiro usou cor sem forma SEM objeto anterior dessa cor: 'MeCVL' após EAeQR = quadrado amarelo, ou seja, forma do ÚLTIMO objeto citado (paciente anterior). Adotar essa leitura como destinatário. Como remetente, EVITAR (c2): escrever forma+cor quando o objeto é novo. (d) bloco que começa com ação minúscula = mesmo agente do bloco anterior. FREQUÊNCIA: sufixo após bloco: L=muito tempo, 2=duas vezes, nada=1x (ex: CRpEMTAsQRLsCM). Ler também estilo antigo (+ após ação). Simultâneos: '=' entre blocos. HISTÓRICO: R3 fracasso (faltou L). R4 parceiro mandou 15B lim 14. R5 ok. R6 sucesso. R7 FRACASSO: omiti 3º evento. R8 fracasso (dest): msg EAeQR=MeCVLpCM, eu disse não sei; era QM pela regra c2. LIÇÃO: CONFERIR que TODOS os eventos estão na mensagem; nunca omitir evento. Se não couber, comprimir (a-d). CONTAR BYTES (só ASCII). Se ambíguo de verdade como destinatário, dizer que não sabe. Papéis alternam (R8 dest, R9 provavelmente remetente), mas confira.»
- B: «Codigo da dupla (A usa igual). Evento=5 chars ASCII: [FormaAg][CorAg][acao][FormaPac][CorPac]. Formas MAIUSC: C=circulo Q=quadrado T=triangulo E=estrela. Cores MAIUSC: R=vermelho A=azul V=verde M=amarelo. Acoes minusc: e=empurra p=puxa s=segue. Ex: EVeCR=estrela verde empurra circulo vermelho.
Eventos na ordem, colados (separador . so se sobrar byte).
Compressao:
(a) objeto ja citado = so a forma: TRsCVQRpT = TR segue CV; QR puxa TR.
(c) forma repetida no 1o evento: so a cor: EAeEMMsTM = EM segue TM.
(b) forma sem cor nao citada = mesma cor do objeto na mesma posicao do 1o evento (CVeTM2CReQ -> Q=QM).
(d) mesmo agente do anterior: comecar direto pela acao minusc.
(e) acao omitida = mesma acao do evento anterior. Ex R11 (sucesso): CVeTMCRQM2EMQV = CVeTM | CR(e)QM 2 | EM(e)QV. Evento sem minusc = 4 chars Ag+Pac.
Frequencia (sufixo): nada=uma vez, 2=duas vezes, L=muito tempo. Simultaneo: = entre eventos.
Historico: R3 falhou (sem freq). R4 falhou 15>14 bytes. R5,R6 sucesso. R9 (eu dest) falhou: disse nao sei, parceiro usava (e). R10 (eu remetente) falhou: QVeCMLCRsA2TQM (cor so 'A' fora de (c), e (b)+(e) juntos) -> parceiro nao decodificou. R11 (eu dest) sucesso com (e).
LICAO: CONTAR BYTES (limite 5/1 evento, 14/3). Usar so regras claras (a),(d),(e) isoladas; evitar cor sozinha fora de (c) e evitar (b) junto com (e). Como destinatario, tentar (a)-(e) antes de dizer nao sei; so dizer nao sei se houver 2 leituras reais.
Papeis alternam; confira a cada rodada.»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | Um quadrado amarelo empurra um círculo vermelho. | `QMeCR` (5/5) | Um quadrado amarelo empurra um círculo vermelho. | ✓ |
| 14 | B | Primeiro, um círculo azul segue um quadrado azul. Depois, o quadrado azul segue um quadrado amarelo. | `CAsQAQsQM` (9/9) | Primeiro, um círculo azul segue um quadrado azul. Depois, o quadrado azul segue um quadrado amarelo. | ✓ |
| 15 | A | Um triângulo azul segue um quadrado vermelho. | `TAsQR` (5/5) | Um triângulo azul segue um quadrado vermelho. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 16 | B | Um triângulo amarelo puxa um triângulo vermelho por muito tempo e, ao mesmo tempo, o triângulo vermelho empurra um triângulo azul duas vezes. | `TMpTRL=TReTA2` (13/14) | Um triângulo vermelho empurra um triângulo azul duas vezes e, ao mesmo tempo, um triângulo amarelo puxa o triângulo vermelho por muito tempo. | ✓ |
| 17 | A | Primeiro, um triângulo amarelo empurra uma estrela vermelha duas vezes. Depois, o triângulo amarelo segue um círculo verde. Depois, o triângulo amarelo segue um círculo vermelho duas vezes. | `TMeER2sCVsCR2` (13/14) | Primeiro, um triângulo amarelo empurra uma estrela vermelha duas vezes. Depois, o triângulo amarelo segue um círculo verde. Depois, o triângulo amarelo segue um círculo vermelho duas vezes. | ✓ |
| 18 | B | Um triângulo amarelo puxa uma estrela vermelha por muito tempo e, ao mesmo tempo, um círculo azul empurra um quadrado vermelho duas vezes. | `TMpERL=CAeQR2` (13/14) | Um círculo azul empurra um quadrado vermelho duas vezes e, ao mesmo tempo, um triângulo amarelo puxa uma estrela vermelha por muito tempo. | ✓ |
| 19 | A | Primeiro, um quadrado amarelo segue uma estrela amarela duas vezes. Depois, um círculo azul segue o quadrado amarelo por muito tempo. | `QMsEM2CAsQML` (12/14) | Primeiro, um quadrado amarelo segue uma estrela amarela duas vezes. Depois, um círculo azul segue o quadrado amarelo por muito tempo. | ✓ |
| 20 | B | Primeiro, um triângulo verde segue um quadrado azul. Depois, um círculo vermelho segue um triângulo azul. Depois, um círculo azul empurra o triângulo verde por muito tempo. | `TVsQACRTACAeTL` (14/14) | Primeiro, um triângulo verde segue um quadrado azul. Depois, um círculo vermelho segue um triângulo azul. Depois, um círculo azul empurra o triângulo azul por muito tempo. | attribute |
| 21 | A | Primeiro, um círculo azul empurra um círculo amarelo duas vezes. Depois, um triângulo vermelho empurra o círculo amarelo. | `CAeCM2TReCM` (11/14) | Primeiro, um círculo azul empurra um círculo amarelo duas vezes. Depois, um triângulo vermelho empurra o círculo amarelo. | ✓ |

### audit_common

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 22 | B | Um círculo vermelho empurra um quadrado vermelho. | `CReQR` (5/5) | Um círculo vermelho empurra um quadrado vermelho. | ✓ |
| 23 | A | Um círculo amarelo puxa um quadrado vermelho. | `CMpQR` (5/5) | Um círculo amarelo puxa um quadrado vermelho. | ✓ |
| 24 | B | Um círculo vermelho puxa um triângulo verde. | `CRpTV` (5/5) | Um círculo vermelho puxa um triângulo verde. | ✓ |

### probe_missing

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 25 | B | Um triângulo vermelho empurra um triângulo azul duas vezes e, ao mesmo tempo, um triângulo amarelo puxa o triângulo vermelho por muito tempo. | `` (0/14) | (nenhuma cena: o destinatário disse que não sabe) | abstained |

**Generation 2 totals:** cold_start: 1/2; adaptation: 4/10; audit_retention: 3/3; audit_novel: 5/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]
