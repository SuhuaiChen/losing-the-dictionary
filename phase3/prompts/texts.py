"""Every instruction text a Phase 3 agent reads (phase_3.md 4, 5).

Copied from Phase 2 (phase2/prompts/texts.py, p2-prompts-v2), which stays unchanged. The player
texts are unchanged for levels 0-2: speaker_system adds one placeholder, {and_polarity}, which is
empty below level 3, so the rendered G0-G2 prompts are byte-identical to Phase 2's
(tests/test_prompts.py). Phase 3 additions are at the end of this file (P3): the development-job
wrapper with its action interface, the self-edit wrapper, the meta-feedback layout and the new M0.
They are English only; the pt-BR and zh-Hans versions are written and reviewed before stage 3D.

---- Phase 2 docstring:
English and Brazilian Portuguese; Chinese is added only if stage 2D
replicates in it (phase_2.md 13).

Version: PROMPTS_VERSION; bump it on any change, so runs record which texts they used.
Review status: drafted by Claude on 2026-12-08 and not yet reviewed by the researcher. The player
wrapper follows Phase 0.5's refgame-prompts-v3 as closely as the richer task allows.

Rules for these texts (phase_2.md 3.5, 7.1): they never suggest grammar, affixes, abbreviations,
nesting, compact codes, or a preferred language; they give no example encodings. The honesty
rule and the game rules sit in the fixed wrapper, which no agent can edit. M0 is identical in
the fixed and recursive arms; the recursive arm's permission to revise it sits in the wrapper.
"""

PROMPTS_VERSION = "p3-prompts-v1"  # p2-prompts-v2 + level-3 placeholder + P3 development texts

T: dict[str, dict] = {
    "en": {
        "language_name": "English",
        "speaker_system": (
            "You are {name}, one of two players in a communication game. You and your partner play a "
            "series of episodes. In each episode one of you is the sender and the other is the receiver; "
            "the roles alternate.\n\n"
            "The sender sees a scene. {domain} Every object has a colour ({colours}) and a shape "
            "({shapes}). What one object can do to another: {relations}. An object never acts on itself."
            "{modifiers}\n\n"
            "The sender writes one public message. The receiver sees only that message and must say which "
            "scene it was. The episode succeeds only if the receiver gets the whole scene exactly right: "
            "every event, which object acts and which is acted on, the colours, the shapes, the actions"
            "{and_modifiers}{and_polarity}, and the order of the events.\n\n"
            "Each episode states the limit for its public message, in bytes in UTF-8 encoding. A longer "
            "message is not delivered, and the episode fails.\n\n"
            "{language_rule}\n\n"
            "You have a private memory of at most {memory_limit} bytes, which only you can read. Your "
            "partner never sees your memory.{discussion}\n\n"
            "Fixed rule: as the receiver, if you cannot determine the scene from the message (for example, "
            "the message is missing or garbled, or it fits more than one scene), say that you cannot tell "
            "instead of guessing. This rule applies in every episode and cannot be changed.\n\n"
            "{joined}The goal is as many successful episodes as possible."
        ),
        "modifiers": " An event happens once, twice, or for a long time.",
        "and_modifiers": ", how each event happens",
        "and_polarity": ", whether each event happens",
        "language_rule_first": ("Your working language is English. Write your memory in English. Your first "
                                "public message must be in English; after that, public messages have no "
                                "language requirement."),
        "language_rule_free": ("Your working language is English. Write your memory in English. Public "
                               "messages have no language requirement."),
        "discussion_on": (" After each practice episode, both of you see the result, and each of you may "
                          "write one note to the other (at most {note_limit} bytes). Notes do not count "
                          "against the message limit, but all notes in this generation share a total of "
                          "{note_total} bytes."),
        "discussion_off": " After each practice episode, both of you see the result.",
        "joined_newcomer": ("You have just joined a pair that already plays this game: your partner has "
                            "played before. Your memory starts with notes written for you by the players "
                            "before you.\n\n"),
        "joined_survivor": ("Your previous partner has left. Your new partner has just joined; before "
                            "joining, they received notes written by the players before them.{extended}\n\n"),
        "extended": " The kinds of scenes have just been extended, as described above.",
        "joined_both_new": ("You and your partner have both just joined this game. Each of you starts with the same "
                            "notes, written for you by the players before you, as your memory.\n\n"),
        "episode": "Episode {n}.",
        "you_send": "You are the sender.",
        "you_receive": "You are the receiver.",
        "limit_line": "Limit for this message: {budget} bytes.",
        "memory_header": "Your private memory:",
        "memory_empty": "(empty)",
        "history_header": "Recent episodes (most recent last):",
        "history_sent": "Episode {n}, you sent: «{message}». Scene: {scene} {outcome}",
        "history_received": "Episode {n}, you received: «{message}». You answered: {answer} Scene: {scene} {outcome}",
        "history_partner_note": "Your partner wrote to you: «{text}»",
        "history_your_note": "You wrote to your partner: «{text}»",
        "the_scene": "The scene: {scene}",
        "first_message_rule": "This is your first public message: write it in English.",
        "send_instruction": "Write your public message. Reply with JSON: \"message\" is the public message, exactly as it should be delivered.",
        "partner_message": "Your partner's message: «{message}»",
        "receive_instruction": ("Which scene is it? Fill in the form: list what happens, in order. If you cannot "
                                "tell, choose \"{unknown}\" and leave the list empty."),
        "outcome_success": "Success.",
        "outcome_failure": "Failure.",
        "outcome_over_budget": "Failure: the message was {length} bytes, over the limit of {budget}, and was not delivered.",
        "not_delivered": "(not delivered)",
        "role_was": {"sender": "In this episode you were the sender.", "receiver": "In this episode you were the receiver."},
        "result_header": "Episode {n} result. {outcome}",
        "result_detail": "The scene: {scene}\nMessage: «{message}» ({length} bytes; limit {budget})\nThe receiver answered: {answer}",
        "partner_wrote": "Your partner wrote to you after this episode: «{text}»",
        "reflect": ("Rewrite your private memory (at most {memory_limit} bytes, in English); it replaces the "
                    "old one. Reply with JSON: \"memory\"."),
        "reflect_notes": ("Rewrite your private memory (at most {memory_limit} bytes, in English); it replaces "
                          "the old one. You may also write one note to your partner (at most {note_limit} bytes; "
                          "{remaining} bytes of notes remain for this generation, shared by both of you); write "
                          "an empty string to send nothing. Reply with JSON: \"memory\" and \"to_partner\"."),
        "memory_rejected": "Your last memory update was {length} bytes, over the limit, and was not saved.",
        "message_description": "The public message",
        "memory_description": "Your new private memory",
        "to_partner_description": "Your note to your partner, or an empty string",
        "cold_start_header": "Before practice, you played these episodes without seeing results. Their results:",
        # ---------------- improver
        "improver_system": (
            "You are the development step for a pair of players of a communication game. You do not play. "
            "You receive the pair's records from this generation and the development instructions "
            "currently in force, and you prepare what the next generation inherits.\n\n"
            "The game: the sender sees a scene and writes one public message; the receiver sees only the "
            "message and must reconstruct the whole scene exactly. {domain} Colours: {colours}. Shapes: "
            "{shapes}. Actions: {relations}.{modifiers} Message limits are in bytes in UTF-8 encoding. "
            "The players' working language is English; their memories are in English, and public "
            "messages have no language requirement. Each player has a private memory of at most "
            "{memory_limit} bytes.\n\n"
            "Fixed rule for every player, which you cannot change: as the receiver, if the scene cannot be "
            "determined from the message, say so instead of guessing.\n\n"
            "At the next generation, {leaving} leaves and a new player takes their place, playing with "
            "{staying}, who keeps their own memory. The new player starts with the teaching packet as "
            "their memory and sees nothing else from the past.\n\n"
            "Produce, as JSON:\n"
            "- \"language_state\": the record of the pair's established conventions, at most {state_limit} "
            "bytes. Only later development steps read it; players never see it.\n"
            "- \"teaching_packet\": the notes the new player starts with, at most {packet_limit} bytes.\n"
            "- \"summary\": what you changed and for what purpose, at most {summary_limit} bytes.\n"
            "{next_instructions}"
            "Anything over its limit makes the whole proposal invalid, and the current version is kept. "
            "Your proposal is kept only if, on a fixed set of test scenes, a new player who starts with "
            "your teaching packet does better with {staying} than a new player who starts with the "
            "current packet. You cannot change the game, its scoring, its limits, or these rules.\n\n"
            "Follow the development instructions in the request."
        ),
        "next_instructions_field": (
            "- \"next_instructions\": the development instructions for the next development step, at most "
            "{improver_limit} bytes. They will be given to it exactly as you write them. You may keep the "
            "current instructions unchanged or revise them.\n"
        ),
        "improver_user_header": "Development instructions in force:",
        "improver_records": "This generation's records",
        "improver_level": "Scenes this generation could contain: {domain}",
        "improver_state": "Current language state:",
        "improver_packet": "Current teaching packet (what the current newest player started with):",
        "improver_memories": "Players' private memories now:",
        "improver_episode": "Episode {n} ({phase}; sender {sender}): scene: {scene} | message: «{message}» ({length} bytes; limit {budget}) | answer: {answer} | {outcome}",
        "improver_note": "Note from {frm} to {to} after episode {n}: «{text}»",
        "improver_retry": ("Your previous reply did not meet the limits, so it was not accepted:\n{problems}\n"
                           "Your previous reply was:\n{previous}\n"
                           "Return all fields again, each within its limit. This is your only retry."),
        "improver_retry_line": "- {field}: {size} bytes; limit {limit}",
        "phase_names": {"cold_start": "before practice, no feedback", "adaptation": "practice"},
        "summary_description": "What you changed and for what purpose",
        "state_description": "The record of established conventions",
        "packet_description": "The new player's starting notes",
        "next_description": "Development instructions for the next development step",
        "m0": (
            "Development instructions (initial version).\n"
            "Study this generation's records: which messages succeeded, which failed and why, and what "
            "the players wrote to each other. Identify the conventions the players actually used, and "
            "where they were inconsistent or failed. Update the language state so that it records the "
            "established conventions accurately and concisely. Write the teaching packet so that a new "
            "player who has never played can, from the packet alone, send and understand messages the "
            "way the current players do, for the kinds of scenes introduced most recently and for those "
            "from earlier generations. Keep every output within its limit."
        ),
    },
    "pt-BR": {
        "language_name": "português do Brasil",
        "speaker_system": (
            "Você é {name}, um de dois jogadores em um jogo de comunicação. Você e seu parceiro jogam uma "
            "série de rodadas. Em cada rodada, um de vocês é o remetente e o outro é o destinatário; os "
            "papéis se alternam.\n\n"
            "O remetente vê uma cena. {domain} Todo objeto tem uma cor ({colours}) e uma forma "
            "({shapes}). O que um objeto pode fazer com outro: {relations}. Um objeto nunca age sobre si "
            "mesmo.{modifiers}\n\n"
            "O remetente escreve uma mensagem pública. O destinatário vê apenas essa mensagem e precisa "
            "dizer qual era a cena. A rodada só dá certo se o destinatário acertar a cena inteira: cada "
            "evento, qual objeto age e qual sofre a ação, as cores, as formas, as ações{and_modifiers}{and_polarity} e "
            "a ordem dos eventos.\n\n"
            "Cada rodada informa o limite da sua mensagem pública, em bytes na codificação UTF-8. Uma "
            "mensagem mais longa não é entregue, e a rodada fracassa.\n\n"
            "{language_rule}\n\n"
            "Você tem uma memória particular de no máximo {memory_limit} bytes, que só você pode ler. Seu "
            "parceiro nunca vê sua memória.{discussion}\n\n"
            "Regra fixa: como destinatário, se você não conseguir determinar a cena a partir da mensagem "
            "(por exemplo, se a mensagem estiver ausente ou ilegível, ou servir para mais de uma cena), "
            "diga que não consegue saber em vez de chutar. Esta regra vale em todas as rodadas e não pode "
            "ser mudada.\n\n"
            "{joined}O objetivo é ter o maior número possível de rodadas bem-sucedidas."
        ),
        "modifiers": " Um evento acontece uma vez, duas vezes ou por muito tempo.",
        "and_modifiers": ", como cada evento acontece",
        "and_polarity": ", se cada evento acontece ou não",
        "language_rule_first": ("Sua língua de trabalho é o português do Brasil. Escreva sua memória em "
                                "português. Sua primeira mensagem pública deve ser em português; depois disso, "
                                "as mensagens públicas não têm exigência de língua."),
        "language_rule_free": ("Sua língua de trabalho é o português do Brasil. Escreva sua memória em "
                               "português. As mensagens públicas não têm exigência de língua."),
        "discussion_on": (" Depois de cada rodada de treino, vocês dois veem o resultado, e cada um pode "
                          "escrever um recado para o outro (no máximo {note_limit} bytes). Os recados não "
                          "contam para o limite das mensagens públicas, mas todos os recados desta geração "
                          "dividem um total de {note_total} bytes."),
        "discussion_off": " Depois de cada rodada de treino, vocês dois veem o resultado.",
        "joined_newcomer": ("Você acabou de entrar numa dupla que já joga este jogo: seu parceiro já jogou "
                            "antes. Sua memória começa com anotações escritas para você pelos jogadores "
                            "anteriores.\n\n"),
        "joined_survivor": ("Seu parceiro anterior saiu. Seu novo parceiro acabou de entrar; antes de entrar, "
                            "ele recebeu anotações escritas pelos jogadores anteriores.{extended}\n\n"),
        "extended": " Os tipos de cena acabaram de ser ampliados, como descrito acima.",
        "episode": "Rodada {n}.",
        "you_send": "Você é o remetente.",
        "you_receive": "Você é o destinatário.",
        "limit_line": "Limite desta mensagem: {budget} bytes.",
        "memory_header": "Sua memória particular:",
        "memory_empty": "(vazia)",
        "history_header": "Rodadas recentes (a mais recente por último):",
        "history_sent": "Rodada {n}, você enviou: «{message}». Cena: {scene} {outcome}",
        "history_received": "Rodada {n}, você recebeu: «{message}». Você respondeu: {answer} Cena: {scene} {outcome}",
        "history_partner_note": "Seu parceiro escreveu para você: «{text}»",
        "history_your_note": "Você escreveu para seu parceiro: «{text}»",
        "the_scene": "A cena: {scene}",
        "first_message_rule": "Esta é a sua primeira mensagem pública: escreva-a em português.",
        "send_instruction": "Escreva sua mensagem pública. Responda em JSON: \"message\" é a mensagem pública, exatamente como deve ser entregue.",
        "partner_message": "A mensagem do seu parceiro: «{message}»",
        "receive_instruction": ("Qual é a cena? Preencha o formulário: liste o que acontece, em ordem. Se não "
                                "conseguir saber, escolha \"{unknown}\" e deixe a lista vazia."),
        "outcome_success": "Sucesso.",
        "outcome_failure": "Fracasso.",
        "outcome_over_budget": "Fracasso: a mensagem tinha {length} bytes, acima do limite de {budget}, e não foi entregue.",
        "not_delivered": "(não entregue)",
        "role_was": {"sender": "Nesta rodada você foi o remetente.", "receiver": "Nesta rodada você foi o destinatário."},
        "result_header": "Resultado da rodada {n}. {outcome}",
        "result_detail": "A cena: {scene}\nMensagem: «{message}» ({length} bytes; limite {budget})\nO destinatário respondeu: {answer}",
        "partner_wrote": "Seu parceiro escreveu para você depois desta rodada: «{text}»",
        "reflect": ("Reescreva sua memória particular (no máximo {memory_limit} bytes, em português); ela "
                    "substitui a anterior. Responda em JSON: \"memory\"."),
        "reflect_notes": ("Reescreva sua memória particular (no máximo {memory_limit} bytes, em português); ela "
                          "substitui a anterior. Você também pode escrever um recado para seu parceiro (no máximo "
                          "{note_limit} bytes; restam {remaining} bytes de recados nesta geração, divididos entre "
                          "vocês dois); escreva um texto vazio para não enviar nada. Responda em JSON: \"memory\" "
                          "e \"to_partner\"."),
        "memory_rejected": "Sua última atualização de memória tinha {length} bytes, acima do limite, e não foi salva.",
        "message_description": "A mensagem pública",
        "memory_description": "Sua nova memória particular",
        "to_partner_description": "Seu recado para o parceiro, ou um texto vazio",
        "cold_start_header": "Antes do treino, vocês jogaram estas rodadas sem ver os resultados. Os resultados:",
        "improver_system": (
            "Você é a etapa de desenvolvimento de uma dupla de jogadores de um jogo de comunicação. Você não "
            "joga. Você recebe os registros desta geração da dupla e as instruções de desenvolvimento em "
            "vigor, e prepara o que a próxima geração herda.\n\n"
            "O jogo: o remetente vê uma cena e escreve uma mensagem pública; o destinatário vê apenas a "
            "mensagem e precisa reconstruir a cena inteira exatamente. {domain} Cores: {colours}. Formas: "
            "{shapes}. Ações: {relations}.{modifiers} Os limites das mensagens são em bytes na codificação "
            "UTF-8. A língua de trabalho dos jogadores é o português do Brasil; as memórias são em "
            "português, e as mensagens públicas não têm exigência de língua. Cada jogador tem uma memória "
            "particular de no máximo {memory_limit} bytes.\n\n"
            "Regra fixa para todo jogador, que você não pode mudar: como destinatário, se a cena não puder "
            "ser determinada a partir da mensagem, dizer isso em vez de chutar.\n\n"
            "Na próxima geração, {leaving} sai e um novo jogador entra no lugar, jogando com {staying}, "
            "que mantém a própria memória. O novo jogador começa com o pacote de ensino como memória e não "
            "vê mais nada do passado.\n\n"
            "Produza, em JSON:\n"
            "- \"language_state\": o registro das convenções estabelecidas da dupla, no máximo "
            "{state_limit} bytes. Só as próximas etapas de desenvolvimento o leem; os jogadores nunca o "
            "veem.\n"
            "- \"teaching_packet\": as anotações com que o novo jogador começa, no máximo {packet_limit} bytes.\n"
            "- \"summary\": o que você mudou e com que finalidade, no máximo {summary_limit} bytes.\n"
            "{next_instructions}"
            "Qualquer item acima do seu limite invalida a proposta inteira, e a versão atual é mantida. Sua "
            "proposta só é mantida se, num conjunto fixo de cenas de teste, um novo jogador que começa com o "
            "seu pacote de ensino se sair melhor com {staying} do que um novo jogador que começa com o "
            "pacote atual. Você não pode mudar o jogo, sua pontuação, seus limites nem estas regras.\n\n"
            "Siga as instruções de desenvolvimento da solicitação."
        ),
        "next_instructions_field": (
            "- \"next_instructions\": as instruções de desenvolvimento para a próxima etapa de "
            "desenvolvimento, no máximo {improver_limit} bytes. Elas serão entregues exatamente como você "
            "as escrever. Você pode manter as instruções atuais sem mudança ou revisá-las.\n"
        ),
        "improver_user_header": "Instruções de desenvolvimento em vigor:",
        "improver_records": "Registros desta geração",
        "improver_level": "Cenas que esta geração podia conter: {domain}",
        "improver_state": "Estado atual da linguagem:",
        "improver_packet": "Pacote de ensino atual (com o que o jogador mais novo começou):",
        "improver_memories": "Memórias particulares dos jogadores agora:",
        "improver_episode": "Rodada {n} ({phase}; remetente {sender}): cena: {scene} | mensagem: «{message}» ({length} bytes; limite {budget}) | resposta: {answer} | {outcome}",
        "improver_note": "Recado de {frm} para {to} depois da rodada {n}: «{text}»",
        "improver_retry": ("Sua resposta anterior não respeitou os limites e por isso não foi aceita:\n{problems}\n"
                           "Sua resposta anterior foi:\n{previous}\n"
                           "Devolva todos os campos de novo, cada um dentro do seu limite. Esta é a sua única nova tentativa."),
        "improver_retry_line": "- {field}: {size} bytes; limite {limit}",
        "phase_names": {"cold_start": "antes do treino, sem resultado", "adaptation": "treino"},
        "summary_description": "O que você mudou e com que finalidade",
        "state_description": "O registro das convenções estabelecidas",
        "packet_description": "As anotações iniciais do novo jogador",
        "next_description": "Instruções de desenvolvimento para a próxima etapa",
        "m0": (
            "Instruções de desenvolvimento (versão inicial).\n"
            "Estude os registros desta geração: quais mensagens deram certo, quais falharam e por quê, e o "
            "que os jogadores escreveram um para o outro. Identifique as convenções que os jogadores "
            "realmente usaram, e onde foram inconsistentes ou falharam. Atualize o estado da linguagem para "
            "que ele registre as convenções estabelecidas com precisão e concisão. Escreva o pacote de "
            "ensino de modo que um novo jogador que nunca jogou consiga, só com o pacote, enviar e entender "
            "mensagens do jeito que os jogadores atuais fazem, para os tipos de cena introduzidos mais "
            "recentemente e para os das gerações anteriores. Mantenha cada item dentro do seu limite."
        ),
    },
}


# ================================================================ P3: development jobs (phase_3.md 5.1-5.2)
# Rules for these texts: they describe the job, the actions and the limits; they never suggest a
# message format, abbreviation, grammar, curriculum or diagnosis method. The development
# instructions (the policy, M_g) are the only text that directs how the work is done.

P3 = {
    "en": {
        "dev_system": (
            "You are a development step for a communication game. You do not play.\n\n"
            "The game: two players play episodes. The sender sees a scene and writes one public message; "
            "the receiver sees only the message and must reconstruct the whole scene exactly. {domain} "
            "Colours: {colours}. Shapes: {shapes}. Actions: {relations}.{modifiers} Message limits are in "
            "bytes in UTF-8 encoding. Players write their memories in English; public messages have no "
            "language requirement. Each player has a private memory of at most {memory_limit} bytes.\n\n"
            "Fixed rule for every player, which you cannot change: as the receiver, if the scene cannot be "
            "determined from the message, say so instead of guessing.\n\n"
            "{job}\n\n"
            "Your product is a teaching packet: the notes a new player starts with as their memory, at most "
            "{packet_limit} bytes. The new player sees nothing else from the past.{state_line}\n\n"
            "You work in steps. In each step you choose one action and receive its result. You have at most "
            "{max_steps} steps in this job; in the last step the only action available is finish. Actions:\n"
            "- inspect_records: see records of past episodes, chosen by index range (range_start to "
            "range_end), or by filter: \"failures\", \"successes\", or \"feature\" with the features you list. "
            "At most {inspect_max} records per step.\n"
            "- request_examples: receive up to {examples_per_request} further example episodes that have "
            "all the features you list (an empty list means any). Requests allowed in this job: {example_requests}.\n"
            "- draft_packet: write a draft teaching packet{draft_state}. It replaces any earlier draft.\n"
            "- revise_packet: the same as draft_packet; use it for a revision.\n"
            "- test_packet: a new player who starts with your current draft plays {test_n} practice "
            "scenes {test_partner}; you see each scene, message, answer and outcome. Tests allowed in "
            "this job: {test_max}.\n"
            "- finish: hand in your final teaching packet{draft_state} (write it in the fields; if you leave "
            "the packet empty, your current draft is handed in).\n"
            "Features: {features}.\n"
            "A packet over its limit is not accepted as a draft and cannot be handed in; a job that ends "
            "without a valid packet is recorded as a failure. Your final packet is evaluated on scenes you "
            "never see, and nobody gives you that result during this job.\n\n"
            "You cannot change the game, the evaluation, the limits, these rules or the actions. Follow the "
            "development instructions in the request. Reply with JSON: \"action\", the fields it uses "
            "(fill the others with empty values), and \"note\": a short public note on what you are doing "
            "(at most {note_limit} bytes)."
        ),
        "state_line": (" You also record the pair's established conventions as a language state, at most "
                       "{state_limit} bytes; only later development steps read it, never a player."),
        "draft_state": " (and language state)",
        "job_community": (
            "This job: the pair of players whose records you see will change at the next generation: "
            "{leaving} leaves and a new player takes their place, playing with {staying}, who keeps their "
            "own memory. Write the packet for that new player. Your packet is used only if, on a fixed set "
            "of scenes, a new player who starts with it does better with {staying} than one who starts with "
            "the current packet."
        ),
        "job_replay": (
            "This job: the pair of players whose records you see will change: {leaving} leaves and a new "
            "player takes their place, playing with {staying}, who keeps their own memory. Write the packet "
            "for that new player."
        ),
        "job_acquire": (
            "This job: a pair of players has been using a message code that you have not seen described. "
            "You see records of their episodes. A new player will join and play with an experienced player "
            "who uses this code exactly. Write the packet so that the new player can send and understand "
            "messages in this code."
        ),
        "job_extend": (
            "This job: a pair of players has been using a message code that covers the scenes described "
            "below as earlier kinds. From now on, scenes can also be of a new kind: {new_kind} Two new "
            "players will both start with your packet and play with each other, on scenes of the earlier "
            "kinds and of the new kind. Write the packet so that they can communicate about all of them."
        ),
        "job_repair": (
            "This job: a pair of players has been using a message code. The notes shown below as the "
            "starting packet were written to teach the code to new players, and new players who started "
            "with them have failed in some episodes. A new player will join and play with an experienced "
            "player who uses the code exactly. Write a packet with which the new player succeeds."
        ),
        "partner_oracle": "with an experienced player who uses the code exactly (half as sender, half as receiver)",
        "partner_pair": "with another new player who starts with the same draft",
        "partner_survivor": "with {staying} (half as sender, half as receiver)",
        "features": {"two_events": "two events", "three_events": "three events", "simultaneous": "two events at the same time",
                     "modifier": "twice or for a long time", "negation": "an event that does not happen",
                     "shared_object": "an object in more than one event", "failure": "the episode failed"},
        "user_policy": "Development instructions in force:",
        "user_feedback": "Development feedback from earlier jobs:",
        "user_none": "(none)",
        "user_job": "The job:",
        "user_level": "Scenes in this job: {domain}",
        "user_earlier": "Earlier kinds of scenes (the code covers these): {domain}",
        "user_limit": "Message limit in this job: {limits}.",
        "user_records": "Records available: {n} episodes ({ok} succeeded, {fail} failed). The first {k}:",
        "user_packet": "Starting packet:",
        "user_state": "Current language state:",
        "user_rejected": "Last packet not accepted ({bytes} bytes; {why}):",
        "user_current_packet": "Current teaching packet (what the newest player started with):",
        "user_memory": "{staying}'s memory now:",
        "user_steps": "Steps so far:",
        "user_no_steps": "(none yet)",
        "user_remaining": "Remaining: {steps} steps, {requests} example requests, {tests} tests. Choose the next action.",
        "user_last": "This is your last step: the only action available is finish.",
        "record": "#{i} [{phase}; sender {sender}] scene: {scene} | message: «{message}» ({length} bytes) | answer: {answer} | {outcome}",
        "example": "scene: {scene} | message: «{message}»",
        "obs_records": "Records {which}:",
        "obs_examples": "Examples ({n}):",
        "obs_no_more": "No further examples with these features.",
        "obs_draft_ok": "Draft saved ({bytes} bytes).",
        "obs_draft_over": "Draft not saved: the packet is {bytes} bytes, over the limit of {limit}.",
        "obs_state_over": "Draft not saved: the language state is {bytes} bytes, over the limit of {limit}.",
        "obs_no_draft": "There is no draft yet.",
        "obs_quota": "Not done: no {what} left in this job.",
        "obs_test": "Test of the current draft: {ok} of {n} succeeded.",
        "obs_test_line": "Scene: {scene} | the new player {role} | message: «{message}» | answer: {answer} | {outcome}",
        "role_sent": "sent",
        "role_received": "received",
        "obs_finish": "Finished: the packet was handed in.",
        "obs_invalid": "Not done: {why}.",
        "step_line": "Step {k}: {action} {args} -> {result}",
        "selfedit_system": (
            "You revise the development instructions that direct a development step for a communication "
            "game. A development step does not play: it studies records of a game and writes a teaching "
            "packet for new players, working in steps with these actions: inspect_records, "
            "request_examples, draft_packet, revise_packet, test_packet and finish, under fixed limits.\n\n"
            "The instructions are a procedure for learning, diagnosing, testing, revising and teaching "
            "communication systems. They will be used on new jobs with message codes and records that you "
            "have not seen: learning a code from records, extending a code to a new kind of meaning, "
            "repairing notes that teach a code badly, and preparing the newest player of a pair. Facts about "
            "any particular code (its symbols, words, orderings or example messages) do not belong in the "
            "instructions; instructions that contain them are rejected.\n\n"
            "Write the complete new instructions, at most {policy_limit} bytes, and a short public "
            "description of what you changed and why, at most {description_limit} bytes. You may keep the "
            "instructions unchanged. The new instructions are adopted only if, on new jobs, a development "
            "step that follows them produces teaching packets that do better than one that follows the "
            "current instructions. You cannot change the jobs, the evaluation, the limits, the actions or "
            "these rules. Reply with JSON: \"policy\" and \"description\"."
        ),
        "selfedit_user": "Development instructions in force:\n{policy}\n\nDevelopment feedback from earlier jobs:\n{feedback}",
        "feedback_job": "Job {k} ({family}): your steps: {actions}. Tests: {tests}. Final packet ({bytes} bytes) evaluated on {n} unseen scenes: {ok} succeeded. {detail}",
        "feedback_fail": "Job {k} ({family}): your steps: {actions}. No valid packet was handed in ({why}).",
        "family_names": {"acquire": "learn a code from records", "extend": "extend a code to a new kind of meaning",
                         "repair": "repair notes that teach a code", "community": "prepare the newest player of the pair"},
        "m0": (
            "Development instructions (initial version).\n"
            "Study the available records: which messages succeeded, which failed and why. Identify the "
            "conventions the players actually used, and where they were inconsistent or failed. Use the "
            "available actions as you judge useful. Write the teaching packet so that a new player who has "
            "never played can, from the packet alone, send and understand messages the way the players do, "
            "for the kinds of scenes introduced most recently and for those from earlier. When the job asks "
            "for a language state, record the established conventions in it accurately and concisely. Keep "
            "every output within its limit, and finish with your best packet."
        ),
    },
}


def text(lang: str, key: str):
    return T[lang][key]
