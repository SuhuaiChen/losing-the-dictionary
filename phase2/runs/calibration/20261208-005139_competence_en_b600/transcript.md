# Transcript: 20261208-005139_competence_en_b600


### competence_L0

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | A red triangle pushes a blue circle. | `A red triangle pushes a blue circle.` (36/600) | A red triangle pushes a blue circle. | ✓ |
| 1 | B | A blue square pushes a green triangle. | `A blue square pushes a green triangle. (The blue square is the one doing the pushing; the green triangle is the one being pushed. One event only.)` (146/600) | A blue square pushes a green triangle. | ✓ |
| 1 | A | A yellow circle pushes a blue triangle. | `A yellow circle pushes a blue triangle.` (39/600) | A yellow circle pushes a blue triangle. | ✓ |
| 1 | B | A red circle follows a green star. | `A red circle follows a green star. (The red circle is the one doing the following; the green star is the one being followed.)` (125/600) | A red circle follows a green star. | ✓ |
| 1 | A | A blue star follows a green triangle. | `A blue star follows a green triangle. (The blue star is the one doing the following; the green triangle is the one being followed.)` (131/600) | A blue star follows a green triangle. | ✓ |
| 1 | B | A red square follows a yellow triangle. | `A red square follows a yellow triangle. (Actor: red square. Acted on: yellow triangle. Action: follows.)` (104/600) | A red square follows a yellow triangle. | ✓ |

### competence_L1

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | First, a red star pulls a red triangle. Then a green square pushes a green circle. | `First, a red star pulls a red triangle. Then, a green square pushes a green circle.` (83/600) | First, a red star pulls a red triangle. Then a green square pushes a green circle. | ✓ |
| 1 | B | First, a red star pulls a red square. Then a blue star follows the red star. | `Two events, in this order. First: a red star pulls a red square (the red star acts, the red square is acted on). Second: a blue star follows the red star (the blue star acts, the red star from the first event is acted on).` (222/600) | First, a red star pulls a red square. Then a blue star follows the red star. | ✓ |
| 1 | A | First, a green star follows a yellow circle. Then a red triangle follows the yellow circle. | `Two events, in this order. First: a green star follows a yellow circle. Then: a red triangle follows the same yellow circle.` (124/600) | First, a green star follows a yellow circle. Then a red triangle follows the yellow circle. | ✓ |
| 1 | B | First, a green triangle follows a blue star. Then a red circle pulls the green triangle. | `Two events, in this order. First: a green triangle follows a blue star (the green triangle is the actor, the blue star is acted on). Second: a red circle pulls the same green triangle (the red circle is the actor, the green triangle is acted on).` (246/600) | First, a green triangle follows a blue star. Then a red circle pulls the green triangle. | ✓ |
| 1 | A | First, a red triangle pushes a green square. Then the red triangle pushes a red square. | `First, a red triangle pushes a green square. Then, the same red triangle pushes a red square.` (93/600) | First, a red triangle pushes a green square. Then the red triangle pushes a red square. | ✓ |
| 1 | B | First, a yellow square pushes a blue star. Then a blue circle pulls the blue star. | `Two events, in this order. First: a yellow square pushes a blue star. Then: a blue circle pulls the same blue star.` (115/600) | First, a yellow square pushes a blue star. Then a blue circle pulls the blue star. | ✓ |

### competence_L2

| # | sender | scene | message (bytes/limit) | answer | result |
|---|---|---|---|---|---|
| 1 | A | A red triangle follows a green star and, at the same time, a green square pushes a red star for a long time. | `Two events happening at the same time: (1) A red triangle follows a green star, once. (2) Simultaneously, a green square pushes a red star for a long time.` (155/600) | A green square pushes a red star for a long time and, at the same time, a red triangle follows a green star. | ✓ |
| 1 | B | First, a yellow star pulls a blue triangle for a long time. Then the blue triangle follows a red star twice. | `First, a yellow star pulls a blue triangle for a long time. Then the blue triangle follows a red star twice.` (108/600) | First, a yellow star pulls a blue triangle for a long time. Then the blue triangle follows a red star twice. | ✓ |
| 1 | A | First, a blue triangle pulls a blue square twice. Then a red star follows a yellow circle. | `Two events, in order. First: a blue triangle pulls a blue square, twice. Then (after that, not at the same time): a red star follows a yellow circle, once.` (155/600) | First, a blue triangle pulls a blue square twice. Then a red star follows a yellow circle. | ✓ |
| 1 | B | First, a yellow square pulls a blue star twice. Then the yellow square pushes a red star. Then a blue circle follows the blue star twice. | `Three events, in this order, none at the same time. 1) A yellow square pulls a blue star twice. 2) Then the same yellow square pushes a red star once. 3) Then a blue circle follows the same blue star twice.` (206/600) | First, a yellow square pulls a blue star twice. Then the yellow square pushes a red star. Then a blue circle follows the blue star twice. | ✓ |
| 1 | A | First, a yellow triangle pushes a red square twice. Then a blue circle pulls the red square. Then the yellow triangle pulls a blue triangle. | `Three events, one after another (none at the same time). 1) First, the yellow triangle pushes the red square twice. 2) Then the blue circle pulls the red square once. 3) Then the yellow triangle pulls the blue triangle once.` (224/600) | First, a yellow triangle pushes a red square twice. Then a blue circle pulls the red square. Then the yellow triangle pulls a blue triangle. | ✓ |
| 1 | B | First, a red square pushes a yellow star twice. Then a yellow circle pulls a blue square and, at the same time, the yellow star follows a blue star. | `First, a red square pushes a yellow star twice. Then, at the same time: a yellow circle pulls a blue square once, and the yellow star follows a blue star once.` (159/600) | First, a red square pushes a yellow star twice. Then a yellow circle pulls a blue square and, at the same time, the yellow star follows a blue star. | ✓ |