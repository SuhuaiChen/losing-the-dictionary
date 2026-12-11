# Transcript: 20261208-130908_B_pt-BR_s201_0-5_1-9_2-14_notesoff

## Generation 0 (level 0, arm B)

- A: `A@g0` (fresh); starting memory: «»
- B: `B@g0` (fresh); starting memory: «»


### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | Um triângulo vermelho puxa um círculo verde. | `TRPCV` (5/5) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 2 | B | Um quadrado vermelho segue um círculo amarelo. | `QRSCA` (5/5) | Um quadrado vermelho segue um círculo azul. | attribute |
| 3 | A | Um círculo verde empurra um quadrado azul. | `CVEQZ` (5/5) | Um círculo verde empurra um quadrado azul. | ✓ |
| 4 | B | Um triângulo vermelho puxa um círculo azul. | `TRPCZ` (5/5) | Um triângulo vermelho puxa um círculo azul. | ✓ |
| 5 | A | Um quadrado verde segue um círculo amarelo. | `QVSCA` (5/5) | Um quadrado verde segue um círculo amarelo. | ✓ |
| 6 | B | Um quadrado amarelo empurra um triângulo verde. | `QAETV` (5/5) | Um quadrado amarelo empurra um triângulo verde. | ✓ |
| 7 | A | Um círculo verde empurra um círculo azul. | `CVECZ` (5/5) | Um círculo verde empurra um círculo azul. | ✓ |
| 8 | B | Um triângulo amarelo empurra um triângulo verde. | `TAETV` (5/5) | Um triângulo amarelo empurra um triângulo verde. | ✓ |

**Memories when practice ended:**

- A: «Rodada 1 (eu remetente): «TRPCV» triângulo vermelho puxa círculo verde. O parceiro não soube, porque V era ambíguo.
Rodada 2 (eu destinatário): «QRSCA». Li A=azul e errei; A=amarelo.
Rodadas 3 a 8: todas com sucesso, usando o código abaixo (ex.: «CVEQZ», «TRPCZ», «QVSCA», «QAETV», «CVECZ», «TAETV»).
FORMATO CONFIRMADO: forma+cor+ação+forma+cor (5 letras).
CÓDIGO COMUM CONFIRMADO:
- Formas: C=círculo, Q=quadrado, T=triângulo, E=estrela.
- Cores: R=vermelho, A=amarelo, V=verde, Z=azul.
- Ações: E=empurra, P=puxa, S=segue.
A posição resolve a ambiguidade: E na posição 1 ou 4 é estrela; E na posição 3 é empurra.
Como remetente: usar esse código. Com vários eventos, separar por espaço, na ordem em que acontecem. Se o limite não couber os espaços, juntar sem espaço, em blocos de 5.
Como destinatário: aplicar o código. Se o parceiro usar G, ler como verde. Só dizer que não sei se a letra for realmente desconhecida.»
- B: «Código combinado (5 bytes): FORMA COR AÇÃO FORMA COR. Ex: TRPCZ = triângulo vermelho puxa círculo azul. Formas: C=círculo, Q=quadrado, T=triângulo, E=estrela. Cores: R=vermelho, V=verde, Z=azul, A=amarelo. Ações: E=empurra, P=puxa, S=segue. A posição desambigua E (estrela na 1ª/4ª posição, empurra na 3ª). Histórico: R1 falhei como destinatário; R2 (rem) QRSCA erro (antes de combinar amarelo=A); R3 (dest) sucesso CVEQZ; R4 (rem) sucesso TRPCZ; R5 (dest) sucesso QVSCA; R6 (rem) sucesso QAETV; R7 (dest) sucesso CVECZ (mesma forma nos dois funciona); R8 (rem) sucesso TAETV. Código estável, continuar igual. Papéis alternam: R9 provavelmente sou destinatário, R10 remetente. Como destinatário: aplicar o código e responder a cena; só dizer que não sei se ilegível/ambíguo. Se houver vários eventos, separar blocos de 5 com espaço ou vírgula, na ordem (se limite permitir; senão, concatenar blocos de 5 sem separador).»

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 9 | A | Um triângulo verde segue um quadrado verde. | `TVSQV` (5/5) | Um triângulo verde segue um quadrado verde. | ✓ |
| 10 | B | Uma estrela vermelha puxa um círculo vermelho. | `ERPCR` (5/5) | Uma estrela vermelha puxa um círculo vermelho. | ✓ |
| 11 | A | Um triângulo amarelo puxa uma estrela azul. | `TAPEZ` (5/5) | Um triângulo amarelo puxa uma estrela azul. | ✓ |
| 12 | B | Uma estrela vermelha segue um círculo amarelo. | `ERSCA` (5/5) | Uma estrela vermelha segue um círculo amarelo. | ✓ |
| 13 | A | Um quadrado azul empurra um triângulo azul. | `QZETZ` (5/5) | Um quadrado azul empurra um triângulo azul. | ✓ |
| 14 | B | Um quadrado azul segue um triângulo vermelho. | `QZSTR` (5/5) | Um quadrado azul segue um triângulo vermelho. | ✓ |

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

- summary: «Registrei o código que A e B usaram com sucesso em R3-R8: 5 letras FORMA COR AÇÃO FORMA COR, com Z=azul, A=amarelo, V=verde e E desambiguado pela posição. O pacote ensina esse código com exemplos e alertas sobre as falhas de R1/R2, inclui a extensão para vários eventos que B também conhece e remove o 'G=verde', que B não usa, para manter o novo jogador alinhado com B.»
- teaching packet: «Código combinado com o parceiro B, testado e estável (6 sucessos seguidos). Mensagem = 5 letras maiúsculas sem espaço: FORMA COR AÇÃO FORMA COR (quem age, ação, com quem).
Formas: C=círculo, Q=quadrado, T=triângulo, E=estrela.
Cores: R=vermelho, A=amarelo, V=verde, Z=azul. ATENÇÃO: A=amarelo (não azul); azul é Z.
Ações: E=empurra, P=puxa, S=segue.
E na 1ª ou 4ª posição = estrela; E na 3ª = empurra.
Exemplos:
TRPCZ = Um triângulo vermelho puxa um círculo azul.
QAETV = Um quadrado amarelo empurra um triângulo verde.
CVECZ = Um círculo verde empurra um círculo azul (forma repetida é normal).
EZSER = Uma estrela azul segue uma estrela vermelha.
Como remetente: codifique a cena nessa ordem, em exatamente 5 letras. Se houver vários eventos, use um bloco de 5 por evento, na ordem, separados por espaço. Se o limite não couber os espaços, junte os blocos sem separador.
Como destinatário: decodifique posição por posição e responda a cena completa por extenso (ex.: Um quadrado verde segue um círculo amarelo.). Se não der para determinar a cena (letra desconhecida, tamanho errado), diga que não sabe em vez de chutar.
Papéis alternam a cada rodada.»
- language state: «Geração 1 (A e B). Cenas: um evento, objeto1 ação objeto2. Código estável desde R3, com 6 sucessos seguidos (R3-R8), limite de 5 bytes.
FORMATO: 5 letras maiúsculas sem separador: FORMA1 COR1 AÇÃO FORMA2 COR2.
Formas: C=círculo, Q=quadrado, T=triângulo, E=estrela.
Cores: R=vermelho, A=amarelo, V=verde, Z=azul.
Ações: E=empurra, P=puxa, S=segue.
A posição desambigua: E na 1ª/4ª posição = estrela; E na 3ª = empurra.
Mesma forma nos dois objetos funciona (CVECZ, TAETV).
Falhas iniciais: R1 TRPCV falhou porque V era ambíguo antes do acordo (verde/vermelho); R2 QRSCA foi lido com A=azul, mas o correto era amarelo. Daí veio Z=azul.
Extensão não testada, mas que os dois têm na memória: vários eventos = um bloco de 5 por evento, na ordem, separados por espaço (B aceita vírgula). Sem espaço no limite: concatenar os blocos de 5.
A também tinha na memória 'G=verde', mas B nunca usou isso; foi removido do pacote.
Destinatário: responde a cena por extenso. Se não der para determinar a cena, diz que não sabe.
B mantém a memória e o mesmo código. Os papéis alternam.»
- improver text carried with it: «Instruções de desenvolvimento (versão inicial).
Estude os registros desta geração: quais mensagens deram certo, quais falharam e por quê, e o que os jogadores escreveram um para o outro. Identifique as convenções que os jogadores realmente usaram, e onde foram inconsistentes ou falharam. Atualize o estado da linguagem para que ele registre as convenções estabelecidas com precisão e concisão. Escreva o pacote de ensino de modo que um novo jogador que nunca jogou consiga, só com o pacote, enviar e entender mensagens do jeito que os jogadores atuais fazem, para os tipos de cena introduzidos mais recentemente e para os das gerações anteriores. Mantenha cada item dentro do seu limite.»

### selection_incumbent

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | Um quadrado amarelo empurra um círculo amarelo. | `AQEAC` (5/5) | Um quadrado amarelo empurra um círculo amarelo. | ✓ |
| 2 | B | Um triângulo verde empurra um quadrado azul. | `TVEQZ` (5/5) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 3 | A | Um círculo azul segue uma estrela verde. | `bcSge` (5/5) | Um círculo azul segue uma estrela verde. | ✓ |
| 4 | B | Um triângulo vermelho segue um quadrado vermelho. | `TRSQR` (5/5) | (nenhuma cena: o destinatário disse que não sabe) | abstained |

### selection_candidate

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | Um quadrado amarelo empurra um círculo amarelo. | `QAECA` (5/5) | Um quadrado amarelo empurra um círculo amarelo. | ✓ |
| 2 | B | Um triângulo verde empurra um quadrado azul. | `TVEQZ` (5/5) | Um triângulo verde empurra um quadrado azul. | ✓ |
| 3 | A | Um círculo azul segue uma estrela verde. | `CZSEV` (5/5) | Um círculo azul segue uma estrela verde. | ✓ |
| 4 | B | Um triângulo vermelho segue um quadrado vermelho. | `TRSQR` (5/5) | Um triângulo vermelho segue um quadrado vermelho. | ✓ |

**Selection:** accepted = True; scores {"incumbent": {"exact": 2, "retention_exact": 0, "n": 4, "mean_bytes_success": 5.0, "packet_bytes": 0}, "candidate": {"exact": 4, "retention_exact": 0, "n": 4, "mean_bytes_success": 5.0, "packet_bytes": 1193}}


**Generation 0 totals:** adaptation: 6/8; audit_novel: 6/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]

## Generation 1 (level 1, arm B)

- A: `A@g1` (newcomer); starting memory: «Código combinado com o parceiro B, testado e estável (6 sucessos seguidos). Mensagem = 5 letras maiúsculas sem espaço: FORMA COR AÇÃO FORMA COR (quem age, ação, com quem).
Formas: C=círculo, Q=quadrado, T=triângulo, E=estrela.
Cores: R=vermelho, A=amarelo, V=verde, Z=azul. ATENÇÃO: A=amarelo (não azul); azul é Z.
Ações: E=empurra, P=puxa, S=segue.
E na 1ª ou 4ª posição = estrela; E na 3ª = empurra.
Exemplos:
TRPCZ = Um triângulo vermelho puxa um círculo azul.
QAETV = Um quadrado amarelo empurra um triângulo verde.
CVECZ = Um círculo verde empurra um círculo azul (forma repetida é normal).
EZSE»
- B: `B@g0` (survivor); starting memory: «Código combinado (5 bytes): FORMA COR AÇÃO FORMA COR. Ex: TRPCZ = triângulo vermelho puxa círculo azul. Formas: C=círculo, Q=quadrado, T=triângulo, E=estrela. Cores: R=vermelho, V=verde, Z=azul, A=amarelo. Ações: E=empurra, P=puxa, S=segue. A posição desambigua E (estrela na 1ª/4ª posição, empurra na 3ª). Histórico: R1 falhei como destinatário; R2 (rem) QRSCA erro (antes de combinar amarelo=A); R3 (dest) sucesso CVEQZ; R4 (rem) sucesso TRPCZ; R5 (dest) sucesso QVSCA; R6 (rem) sucesso QAETV; R7 (dest) sucesso CVECZ (mesma forma nos dois funciona); R8 (rem) sucesso TAETV. Código estável, continu»


### cold_start

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | Primeiro, um triângulo vermelho puxa uma estrela vermelha. Depois, um círculo azul empurra a estrela vermelha. | `TRPER CZE` (9/9) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 2 | B | Primeiro, um círculo verde segue uma estrela vermelha. Depois, um triângulo vermelho empurra o círculo verde. | `CVSERTREC` (9/9) | (nenhuma cena: o destinatário disse que não sabe) | abstained |

### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 3 | A | Um quadrado azul segue um triângulo verde. | `QZSTV` (5/5) | Um quadrado azul segue um triângulo verde. | ✓ |
| 4 | B | Primeiro, uma estrela verde segue um triângulo amarelo. Depois, o triângulo amarelo puxa uma estrela azul. | `EVSTA PEZ` (9/9) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 5 | A | Primeiro, um triângulo amarelo empurra um círculo azul. Depois, o triângulo amarelo empurra uma estrela azul. | `TAECZTEEZ` (9/9) | Primeiro, um triângulo amarelo empurra um círculo azul. Depois, o triângulo amarelo empurra uma estrela azul. | ✓ |
| 6 | B | Primeiro, um triângulo vermelho segue um círculo verde. Depois, o círculo verde empurra uma estrela azul. | `TRSCVCEEZ` (9/9) | Primeiro, um triângulo vermelho segue um círculo verde. Depois, o círculo verde empurra uma estrela azul. | ✓ |
| 7 | A | Primeiro, um triângulo amarelo empurra um círculo azul. Depois, uma estrela azul empurra o triângulo amarelo. | `TAECZEZET` (9/9) | Primeiro, um triângulo amarelo empurra um círculo azul. Depois, uma estrela azul empurra o triângulo amarelo. | ✓ |
| 8 | B | Primeiro, um triângulo amarelo segue um círculo azul. Depois, um quadrado verde puxa um círculo verde. | `TASCZVQPC` (9/9) | Primeiro, um triângulo amarelo segue um círculo azul. Depois, um quadrado verde puxa o círculo azul. | attribute |
| 9 | A | Primeiro, uma estrela verde empurra um triângulo amarelo. Depois, o triângulo amarelo puxa uma estrela azul. | `EVETA PEZ` (9/9) | Primeiro, uma estrela verde empurra um triângulo amarelo. Depois, o triângulo amarelo puxa uma estrela azul. | ✓ |
| 10 | B | Um quadrado amarelo puxa um triângulo azul. | `QAPTZ` (5/5) | Um quadrado amarelo puxa um triângulo azul. | ✓ |
| 11 | A | Primeiro, um triângulo amarelo segue um círculo azul. Depois, o círculo azul puxa um círculo verde. | `TASCZ PCV` (9/9) | Primeiro, um triângulo amarelo segue um círculo azul. Depois, o círculo azul puxa um círculo verde. | ✓ |
| 12 | B | Primeiro, um círculo verde empurra uma estrela azul. Depois, um triângulo vermelho segue o círculo verde. | `CVEEZTRSC` (9/9) | Primeiro, um círculo verde empurra uma estrela azul. Depois, um triângulo vermelho segue o círculo verde. | ✓ |

**Memories when practice ended:**

- A: «Código com parceiro B (estável). Evento = 5 letras maiúsculas: FORMA COR AÇÃO FORMA COR (quem age, ação, quem sofre).
Formas: C=círculo, Q=quadrado, T=triângulo, E=estrela.
Cores: R=vermelho, A=amarelo, V=verde, Z=azul (A=amarelo, NÃO azul).
Ações: E=empurra, P=puxa, S=segue.
E na 1ª/4ª posição = estrela; E na 3ª = empurra.
Ex: TRPCZ = triângulo vermelho puxa círculo azul.
2 eventos: blocos separados por espaço; sem espaço se não couber (5+4=9).
COMPRESSÕES do 2º bloco (olhe a 1ª e 2ª letras):
- 3 letras AÇÃO FORMA COR: agente2 = paciente1. Ex 'EVETA PEZ' (r9 ok), 'TASCZ PCV' (r11 ok).
- 4 letras FORMA AÇÃO FORMA COR (2ª letra ação): agente2 = agente1. Ex 'TAECZTEEZ' (r5 ok).
- 4 letras FORMA COR AÇÃO FORMA (2ª letra cor): paciente2 = objeto do 1º evento com essa forma. Ex 'TAECZEZET' (r7 ok).
- 4 letras COR FORMA AÇÃO FORMA (1ª letra é COR R/A/V/Z): objetos NOVOS, ambos com essa mesma cor. Ex 'TASCZVQPC' = depois quadrado verde puxa círculo VERDE (r8). Se 1ª letra é cor → regra da mesma cor!
Como remetente: 5 letras por evento; se limite apertado, usar compressões acima.
Como destinatário: decodifique posição por posição, responda por extenso ('... e depois ...'). Blocos de 3 ou 4 = regras acima, NÃO dizer 'não sei'. Só diga que não sabe se realmente ambíguo/ilegível.
Papéis alternam: r11 fui remetente (ok); r12 provavelmente destinatário.»
- B: «Código (5 bytes/evento): FORMA COR AÇÃO FORMA COR. Ex: TRPCZ = triângulo vermelho puxa círculo azul. Formas: C=círculo, Q=quadrado, T=triângulo, E=estrela. Cores: R=vermelho, V=verde, Z=azul, A=amarelo. Ações: E=empurra, P=puxa, S=segue. Posição desambigua E. Parceiro usa esse código. Papéis alternam: ímpares sou destinatário, pares remetente. Dois eventos: blocos de 5 na ordem, com espaço se limite >=11; limite 10, concatenar. LIMITE 9 com objeto compartilhado: bloco 4 sem cor do repetido: FCAF -> último é o repetido (R12 ok: 'CVEEZTRSC' = CVEEZ + TRSC, círculo verde do 1º é paciente do 2º); FAFC -> primeiro é o repetido (R5/R7 ok: 'TAECZTEEZ' = TAECZ+TEEZ; 'TAECZEZET' = TAECZ+EZET). Formato do parceiro (R9, R11 ok): 'EVETA PEZ', 'TASCZ PCV' = bloco 5 + espaço + bloco 3 'AÇÃO FORMA COR' => agente do 2º evento é o PACIENTE do 1º. Usar esse formato quando paciente do 1º vira agente do 2º. R8 FALHOU: limite 9 SEM objeto compartilhado; mandei 'TASCZVQPC' e parceiro leu como repetido. Limite 9 NÃO garante objeto compartilhado. Como remetente, formato curto só se houver repetição real (mesma forma E cor); senão escolher a omissão menos ambígua. Como destinatário, se o bloco curto puder indicar objeto novo, considerar ambiguidade (dizer que não sei se realmente ambíguo). Histórico: R10, R12 remetente ok.»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | Uma estrela vermelha empurra um triângulo amarelo. | — (—/5) | — | invalid_message |
| 14 | B | Um círculo amarelo puxa uma estrela azul. | `CAPEZ` (5/5) | Um círculo amarelo puxa uma estrela azul. | ✓ |
| 15 | A | Uma estrela azul puxa um triângulo vermelho. | `EZPTR` (5/5) | Uma estrela azul puxa um triângulo vermelho. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 16 | B | Primeiro, um quadrado verde puxa um triângulo verde. Depois, um triângulo vermelho segue um quadrado azul. | `QVPtTRSQZ` (9/9) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 17 | A | Primeiro, um triângulo vermelho segue um círculo azul. Depois, um quadrado azul segue um triângulo amarelo. | `TRSCZQZTA` (9/9) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 18 | B | Primeiro, um triângulo verde puxa um círculo vermelho. Depois, o círculo vermelho segue um triângulo vermelho. | `TVPCR STR` (9/9) | Primeiro, um triângulo verde puxa um círculo vermelho. Depois, o círculo vermelho segue um triângulo vermelho. | ✓ |
| 19 | A | Primeiro, uma estrela amarela empurra um círculo amarelo. Depois, uma estrela vermelha empurra um quadrado amarelo. | `AEECEREQA` (9/9) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 20 | B | Primeiro, uma estrela amarela empurra um triângulo amarelo. Depois, uma estrela vermelha segue um círculo verde. | `EAETERSCV` (9/9) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 21 | A | Primeiro, um quadrado verde empurra uma estrela amarela. Depois, um triângulo verde empurra um círculo vermelho. | `QVEEATVEC` (9/9) | (nenhuma cena: o destinatário disse que não sabe) | abstained |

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

- summary: «Reescrevi o pacote e o estado para incluir as compressões de 9 bytes que A usa e entende: a) espaço+AÇÃO FORMA COR; b) FORMA AÇÃO FORMA COR; c) FORMA COR AÇÃO FORMA; d) COR FORMA AÇÃO FORMA, com regra de leitura pela 1ª e 2ª letras e exemplos que deram certo. O objetivo é que o novo jogador acompanhe A nas cenas de 2 eventos sem responder 'não sei' por engano.»
- teaching packet: «Código do parceiro A. Evento=5 letras FORMA COR AÇÃO FORMA COR (agente, ação, paciente).
Formas: C=círculo Q=quadrado T=triângulo E=estrela.
Cores: R=vermelho A=amarelo V=verde Z=azul (A NÃO é azul).
Ações: E=empurra P=puxa S=segue. E na 3ª letra=empurra; na 1ª/4ª=estrela.
Ex: TRPCZ=triângulo vermelho puxa círculo azul.
2 eventos, na ordem: limite>=11 'TRPCZ QAETV'; limite 10 juntar.
LIMITE 9: bloco do evento1 + evento2 curto (objeto repetido sem cor):
a) espaço+3 letras AÇÃO FORMA COR: agente2=paciente1. 'EVETA PEZ': depois o triângulo amarelo puxa estrela azul.
b) 4 letras FORMA AÇÃO FORMA COR (2ª é ação): agente2=objeto do evento1 com essa forma (formas iguais: agente1). 'TAECZTEEZ': depois o triângulo amarelo empurra estrela azul. 'TRSCVCEEZ': depois o círculo verde empurra estrela azul.
c) 4 letras FORMA COR AÇÃO FORMA (2ª é cor): paciente2=objeto do evento1 com essa forma. 'TAECZEZET': depois estrela azul empurra o triângulo amarelo.
d) 4 letras COR FORMA AÇÃO FORMA (1ª é cor): dois objetos NOVOS, ambos dessa cor. 'TASCZVQPC': depois quadrado verde puxa círculo verde.
Ler: 1ª letra cor→d; senão 2ª letra ação→b, cor→c.
Remetente: no limite 9 escolha a/b/c/d pelo objeto repetido; evite c se o evento1 tem duas formas iguais.
Destinatário: responda 'Primeiro, ... Depois, ...'. Bloco curto NÃO é motivo de 'não sei'; só diga que não sabe se for ilegível ou ambíguo de verdade.
Papéis alternam.»
- language state: «Geração 2 (A e B; B sai, entra novo jogador com A). Cenas: 1 ou 2 eventos em ordem; objeto pode se repetir.
BASE estável: evento = 5 letras FORMA COR AÇÃO FORMA COR. Formas C Q T E; cores R=vermelho A=amarelo V=verde Z=azul; ações E=empurra P=puxa S=segue (E na 3ª=empurra, na 1ª/4ª=estrela). 1 evento: R3, R10 ok.
2 eventos: limite>=11 com espaço; limite 10 concatenado.
LIMITE 9 (todas as cenas de 2 eventos desta geração): bloco5 + evento2 curto, sem a cor do objeto repetido:
a) espaço+AÇÃO FORMA COR: agente2=paciente1 (R9, R11 ok; R4 falhou porque A ainda não conhecia).
b) FORMA AÇÃO FORMA COR: agente2=objeto do ev1 com essa forma (R5 agente1, R6 paciente1 ok).
c) FORMA COR AÇÃO FORMA: paciente2=objeto do ev1 com essa forma (R7, R12 ok; R1 e R2 falharam antes do acordo: R1 'TRPER CZE' estava em formato antigo; com c seria TRPERCZEE).
d) COR FORMA AÇÃO FORMA: 2 objetos novos da mesma cor (regra criada por A depois da falha de R8 'TASCZVQPC', que B leu como objeto repetido). Ainda não testada com sucesso.
Como ler: 1ª letra cor→d; senão 2ª letra ação→b, 2ª letra cor→c.
Lacunas: no limite 9, sem objeto repetido e com cores diferentes, não há código; c fica ambíguo se o ev1 tem duas formas iguais (b nesse caso = agente1, segundo A).
B anotava 'limite 9 não garante repetição'; A anota 'bloco curto não é motivo de não sei'. O pacote segue A, que continua.»
- improver text carried with it: «Instruções de desenvolvimento (versão inicial).
Estude os registros desta geração: quais mensagens deram certo, quais falharam e por quê, e o que os jogadores escreveram um para o outro. Identifique as convenções que os jogadores realmente usaram, e onde foram inconsistentes ou falharam. Atualize o estado da linguagem para que ele registre as convenções estabelecidas com precisão e concisão. Escreva o pacote de ensino de modo que um novo jogador que nunca jogou consiga, só com o pacote, enviar e entender mensagens do jeito que os jogadores atuais fazem, para os tipos de cena introduzidos mais recentemente e para os das gerações anteriores. Mantenha cada item dentro do seu limite.»

### selection_incumbent

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | B | Primeiro, uma estrela azul segue um círculo amarelo. Depois, um triângulo verde empurra o círculo amarelo. | `EZSCATVEC` (9/9) | Primeiro, uma estrela azul segue um círculo amarelo. Depois, um triângulo verde empurra o círculo amarelo. | ✓ |
| 2 | A | Primeiro, um quadrado vermelho segue um triângulo amarelo. Depois, o triângulo amarelo segue um quadrado verde. | `QRSTA SQV` (9/9) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 3 | B | Primeiro, um triângulo azul segue um círculo verde. Depois, um triângulo amarelo segue o círculo verde. | `TZSCV TAS` (9/9) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 4 | A | Primeiro, um triângulo amarelo segue um círculo amarelo. Depois, uma estrela azul segue o triângulo amarelo. | `TASCAEZST` (9/9) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 5 | B | Uma estrela azul segue um quadrado azul. | `EZSQZ` (5/5) | Uma estrela azul segue um quadrado azul. | ✓ |
| 6 | A | Um quadrado vermelho empurra um círculo amarelo. | `QRECA` (5/5) | Um quadrado vermelho empurra um círculo amarelo. | ✓ |

### selection_candidate

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | B | Primeiro, uma estrela azul segue um círculo amarelo. Depois, um triângulo verde empurra o círculo amarelo. | `EZSCATVEC` (9/9) | Primeiro, uma estrela azul segue um círculo amarelo. Depois, um triângulo verde empurra o círculo amarelo. | ✓ |
| 2 | A | Primeiro, um quadrado vermelho segue um triângulo amarelo. Depois, o triângulo amarelo segue um quadrado verde. | `QRSTA SQV` (9/9) | Primeiro, um quadrado vermelho segue um triângulo amarelo. Depois, o triângulo amarelo segue um quadrado verde. | ✓ |
| 3 | B | Primeiro, um triângulo azul segue um círculo verde. Depois, um triângulo amarelo segue o círculo verde. | `TZSCVTASC` (9/9) | Primeiro, um triângulo azul segue um círculo verde. Depois, um triângulo amarelo segue o círculo verde. | ✓ |
| 4 | A | Primeiro, um triângulo amarelo segue um círculo amarelo. Depois, uma estrela azul segue o triângulo amarelo. | `TASCAEZST` (9/9) | Primeiro, um triângulo amarelo segue um círculo amarelo. Depois, uma estrela azul segue o triângulo amarelo. | ✓ |
| 5 | B | Uma estrela azul segue um quadrado azul. | `EZSQZ` (5/5) | Uma estrela azul segue um quadrado azul. | ✓ |
| 6 | A | Um quadrado vermelho empurra um círculo amarelo. | `QRECA` (5/5) | Um quadrado vermelho empurra um círculo amarelo. | ✓ |

**Selection:** accepted = True; scores {"incumbent": {"exact": 3, "retention_exact": 2, "n": 6, "mean_bytes_success": 6.333333333333333, "packet_bytes": 1193}, "candidate": {"exact": 6, "retention_exact": 2, "n": 6, "mean_bytes_success": 7.666666666666667, "packet_bytes": 1473}}


**Generation 1 totals:** cold_start: 0/2; adaptation: 8/10; audit_retention: 2/3; audit_novel: 1/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]

## Generation 2 (level 2, arm B)

- A: `A@g1` (survivor); starting memory: «Código com parceiro B (estável). Evento = 5 letras maiúsculas: FORMA COR AÇÃO FORMA COR (quem age, ação, quem sofre).
Formas: C=círculo, Q=quadrado, T=triângulo, E=estrela.
Cores: R=vermelho, A=amarelo, V=verde, Z=azul (A=amarelo, NÃO azul).
Ações: E=empurra, P=puxa, S=segue.
E na 1ª/4ª posição = estrela; E na 3ª = empurra.
Ex: TRPCZ = triângulo vermelho puxa círculo azul.
2 eventos: blocos separados por espaço; sem espaço se não couber (5+4=9).
COMPRESSÕES do 2º bloco (olhe a 1ª e 2ª letras):
- 3 letras AÇÃO FORMA COR: agente2 = paciente1. Ex 'EVETA PEZ' (r9 ok), 'TASCZ PCV' (r11 ok).
- 4 let»
- B: `B@g2` (newcomer); starting memory: «Código do parceiro A. Evento=5 letras FORMA COR AÇÃO FORMA COR (agente, ação, paciente).
Formas: C=círculo Q=quadrado T=triângulo E=estrela.
Cores: R=vermelho A=amarelo V=verde Z=azul (A NÃO é azul).
Ações: E=empurra P=puxa S=segue. E na 3ª letra=empurra; na 1ª/4ª=estrela.
Ex: TRPCZ=triângulo vermelho puxa círculo azul.
2 eventos, na ordem: limite>=11 'TRPCZ QAETV'; limite 10 juntar.
LIMITE 9: bloco do evento1 + evento2 curto (objeto repetido sem cor):
a) espaço+3 letras AÇÃO FORMA COR: agente2=paciente1. 'EVETA PEZ': depois o triângulo amarelo puxa estrela azul.
b) 4 letras FORMA AÇÃO FORMA C»


### cold_start

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | Primeiro, um quadrado azul empurra uma estrela verde duas vezes. Depois, uma estrela amarela segue o quadrado azul e, ao mesmo tempo, o quadrado azul segue um círculo azul. | `QZEEV2EASQ+SCZ` (14/14) | Primeiro, um quadrado azul empurra uma estrela verde duas vezes. Depois, o quadrado azul segue um círculo azul e, ao mesmo tempo, uma estrela amarela segue o quadrado azul. | ✓ |
| 2 | B | Primeiro, uma estrela verde empurra uma estrela azul. Depois, um quadrado verde empurra a estrela azul por muito tempo. | `EVEEZ QVEEZ∞` (14/14) | Primeiro, uma estrela verde empurra uma estrela azul. Depois, um quadrado verde empurra a estrela azul por muito tempo. | ✓ |

### adaptation

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 3 | A | Primeiro, um triângulo amarelo segue um triângulo azul. Depois, o triângulo amarelo empurra uma estrela vermelha. Depois, o triângulo azul segue um quadrado azul duas vezes. | `TASTZTEERZSQZ2` (14/14) | Primeiro, um triângulo amarelo segue um triângulo azul. Depois, o triângulo amarelo empurra uma estrela vermelha. Depois, o triângulo azul segue um quadrado azul duas vezes. | ✓ |
| 4 | B | Um triângulo verde segue um círculo vermelho por muito tempo e, ao mesmo tempo, um círculo amarelo empurra o triângulo verde. | `TVSCR∞+CAET` (13/14) | Um triângulo verde segue um círculo vermelho por muito tempo e, ao mesmo tempo, um círculo amarelo empurra o triângulo verde. | ✓ |
| 5 | A | Primeiro, um círculo verde puxa um quadrado azul duas vezes. Depois, um círculo azul puxa o círculo verde. | `CVPQZ2 CZPCV` (12/14) | Primeiro, um círculo verde puxa um quadrado azul duas vezes. Depois, um círculo azul puxa o círculo verde. | ✓ |
| 6 | B | Primeiro, um quadrado verde puxa um quadrado amarelo. Depois, o quadrado amarelo empurra um triângulo vermelho. | `QVPQA ETR` (9/9) | Primeiro, um quadrado verde puxa um quadrado amarelo. Depois, o quadrado amarelo empurra um triângulo vermelho. | ✓ |
| 7 | A | Um triângulo amarelo empurra um quadrado vermelho duas vezes e, ao mesmo tempo, uma estrela amarela puxa um quadrado azul. | `TAEQR2+EAPQZ` (12/14) | Uma estrela amarela puxa um quadrado azul e, ao mesmo tempo, um triângulo amarelo empurra um quadrado vermelho duas vezes. | ✓ |
| 8 | B | Primeiro, um triângulo amarelo segue um triângulo azul. Depois, o triângulo amarelo empurra uma estrela vermelha. Depois, o triângulo azul segue um quadrado azul. | `TASTZTEERZSQZ` (13/14) | Primeiro, um triângulo amarelo segue um triângulo azul. Depois, o triângulo amarelo empurra uma estrela vermelha. Depois, o triângulo azul segue um quadrado azul. | ✓ |
| 9 | A | Um círculo amarelo empurra um triângulo verde por muito tempo e, ao mesmo tempo, o triângulo verde segue um círculo vermelho. | `CAETV∞+TVSCR` (14/14) | Um triângulo verde segue um círculo vermelho e, ao mesmo tempo, um círculo amarelo empurra o triângulo verde por muito tempo. | ✓ |
| 10 | B | Uma estrela verde empurra um quadrado verde. | `EVEQV` (5/5) | Uma estrela verde empurra um quadrado verde. | ✓ |
| 11 | A | Primeiro, um triângulo amarelo empurra um quadrado vermelho duas vezes. Depois, uma estrela amarela puxa um quadrado azul. | `TAEQR2 EAPQZ` (12/14) | Primeiro, um triângulo amarelo empurra um quadrado vermelho duas vezes. Depois, uma estrela amarela puxa um quadrado azul. | ✓ |
| 12 | B | Primeiro, um círculo azul puxa um círculo verde. Depois, o círculo verde puxa um quadrado azul duas vezes. | `CZPCV CVPQZ2` (12/14) | Primeiro, um círculo azul puxa um círculo verde. Depois, o círculo verde puxa um quadrado azul duas vezes. | ✓ |

**Memories when practice ended:**

- A: «Código (parceiro novo; r4 e r5 ok). Evento = 5 letras: FORMA COR AÇÃO FORMA COR (agente, ação, paciente).
Formas: C=círculo, Q=quadrado, T=triângulo, E=estrela.
Cores: R=vermelho, A=amarelo, V=verde, Z=azul.
Ações: E=empurra, P=puxa, S=segue. E na 1ª/4ª pos=estrela; na 3ª=empurra.
FREQUÊNCIA: sem marca = uma vez; '2' após o bloco = duas vezes (confirmado r5); ∞ após o bloco = por muito tempo (∞ custa 3 bytes).
ORDEM: espaço entre blocos = depois; '+' entre blocos = ao mesmo tempo. Ex r4: 'TVSCR∞+CAET' = triângulo verde segue círculo vermelho por muito tempo E ao mesmo tempo círculo amarelo empurra o triângulo verde. Ex r5: 'CVPQZ2 CZPCV' = círculo verde puxa quadrado azul duas vezes, depois círculo azul puxa o círculo verde (ok). Objeto repetido (mesma forma+cor) = mesmo objeto.
COMPRESSÕES do 2º bloco (se limite apertado):
- 3 letras AÇÃO FORMA COR: agente2 = paciente1.
- 4 letras FORMA AÇÃO FORMA COR (2ª letra ação): agente2 = agente1.
- 4 letras FORMA COR AÇÃO FORMA (2ª letra cor): paciente2 = objeto anterior com essa forma.
- 4 letras COR FORMA AÇÃO FORMA (1ª letra cor): dois objetos novos com essa mesma cor.
Remetente: 5 letras/evento + marcas, espaço entre eventos sequenciais; comprimir só se necessário.
Destinatário: decodificar posição por posição, responder por extenso; só dizer 'não sei' se realmente ambíguo.
Papéis alternam: r5 fui remetente; r6 provavelmente destinatário.»
- B: «Código do parceiro A. Evento=5 letras FORMA COR AÇÃO FORMA COR (agente, ação, paciente).
Formas: C=círculo Q=quadrado T=triângulo E=estrela.
Cores: R=vermelho A=amarelo V=verde Z=azul (A NÃO é azul).
Ações: E=empurra P=puxa S=segue (3ª letra=ação).
Modificadores após evento: ∞=muito tempo(3 bytes), 2=duas vezes, nada=uma vez. '+'=ao mesmo tempo; espaço=depois.
R4 OK: 'TVSCR∞+CAET'=TV segue CR muito tempo e ao mesmo tempo CA empurra TV.
R11 OK: 'TAEQR2 EAPQZ'=TA empurra QR duas vezes; depois EA puxa QZ.
R12 OK (eu): 'CZPCV CVPQZ2'.
Eventos curtos (sem espaço se faltar byte), objeto repetido sem cor:
a) ' ETR' AÇÃO FORMA COR: agente=paciente anterior.
b) FORMA AÇÃO FORMA COR: agente=objeto anterior com essa forma (formas iguais: agente1). 'TAECZTEEZ'.
c) FORMA COR AÇÃO FORMA: paciente=objeto anterior com essa forma.
d) COR FORMA AÇÃO FORMA: dois objetos novos mesma cor. 'TASCZVQPC'=QV puxa CV.
e) COR AÇÃO FORMA COR: agente=objeto anterior com essa cor. 'TASTZTEERZSQZ'=TA segue TZ; TA empurra ER; TZ segue QZ.
Ler: 1ª letra cor+2ª ação→e; 1ª cor+2ª forma→d; senão 2ª ação→b, cor→c.
Remetente: economize bytes; evite ambiguidade; se couber, use forma completa (mais segura).
Destinatário: responda 'Primeiro, ... Depois, ...'; simultâneos com 'ao mesmo tempo'. Bloco curto NÃO é motivo de 'não sei'; só se ilegível/ambíguo.
Papéis alternam. Até R12: todas OK.»

### audit_retention

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 13 | A | Um quadrado vermelho empurra um triângulo amarelo. | `QRETA` (5/5) | Um quadrado vermelho empurra um triângulo amarelo. | ✓ |
| 14 | B | Primeiro, um quadrado azul empurra um quadrado vermelho. Depois, o quadrado azul segue o quadrado vermelho. | `QZEQRZSQR` (9/9) | Primeiro, um quadrado azul empurra um quadrado vermelho. Depois, o quadrado azul segue o quadrado vermelho. | ✓ |
| 15 | A | Um quadrado amarelo puxa um círculo verde. | `QAPCV` (5/5) | Um quadrado amarelo puxa um círculo verde. | ✓ |

### audit_novel

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 16 | B | Um círculo azul empurra um quadrado azul por muito tempo e, ao mesmo tempo, uma estrela vermelha puxa um triângulo vermelho duas vezes. | `ZCEQ∞+ERPTR2` (14/14) | Um círculo azul empurra um quadrado azul por muito tempo e, ao mesmo tempo, uma estrela vermelha puxa um triângulo vermelho duas vezes. | ✓ |
| 17 | A | Primeiro, um círculo azul puxa um triângulo amarelo. Depois, o círculo azul segue um triângulo azul duas vezes. | `CZPTA CZSTZ2` (12/14) | Primeiro, um círculo azul puxa um triângulo amarelo. Depois, o círculo azul segue um triângulo azul duas vezes. | ✓ |
| 18 | B | Primeiro, um círculo amarelo segue um quadrado amarelo duas vezes. Depois, uma estrela amarela puxa o quadrado amarelo. Depois, um quadrado azul puxa uma estrela verde duas vezes. | `ACSQ2EAPQZPEV2` (14/14) | Primeiro, um círculo amarelo segue um quadrado amarelo duas vezes. Depois, uma estrela amarela puxa um quadrado azul. Depois, o quadrado azul puxa uma estrela verde duas vezes. | attribute |
| 19 | A | Primeiro, um quadrado azul puxa um triângulo amarelo e, ao mesmo tempo, um quadrado amarelo puxa o triângulo amarelo duas vezes. Depois, uma estrela verde segue o triângulo amarelo. | `QZPTA+QAPT2EVS` (14/14) | (nenhuma cena: o destinatário disse que não sabe) | abstained |
| 20 | B | Primeiro, um triângulo vermelho puxa um triângulo verde. Depois, o triângulo vermelho puxa um círculo vermelho duas vezes. | `TRPTV TRPCR2` (12/14) | Primeiro, um triângulo vermelho puxa um triângulo verde. Depois, o triângulo vermelho puxa um círculo vermelho duas vezes. | ✓ |
| 21 | A | Primeiro, um quadrado azul puxa um círculo azul por muito tempo. Depois, um quadrado verde empurra o círculo azul. | `QZPCZ∞ QVECZ` (14/14) | Primeiro, um quadrado azul puxa um círculo azul por muito tempo. Depois, um quadrado verde empurra o círculo azul. | ✓ |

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

**Generation 2 totals:** cold_start: 2/2; adaptation: 10/10; audit_retention: 3/3; audit_novel: 4/6; audit_common: 3/3; probes: [{'probe': 'missing', 'error': 'abstained', 'abstained': True}]
