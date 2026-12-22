# Exercici 5: top_k i top_p

**Objectiu:** veure com limitem els candidats entre els quals el model tria el token següent.

**Predicció (abans de començar):** què creieu que passarà si el model només pot triar entre 2 candidats? I si pot triar entre tots?

**La vostra predicció:** Crec que el model triarà sobretot l'opció més probable, tant si només pot triar entre 2 candidats com si pot triar entre tots. Per tant, crec que sortiran pocs emojis diferents en els dos casos.

- `top_k`: només es consideren els *k* tokens més probables (`top_k` 0 desactiva aquest límit).
- `top_p`: només es consideren els tokens més probables fins a sumar aquesta probabilitat (`top_p` 1 vol dir tots).

1. **Actualitzeu `lab.py`:** afegiu les opcions `--top_k` i `--top_p`. Van dins d'`options` i només s'han d'enviar si s'indiquen. **Comproveu** que l'script imprimeix les opcions que li passeu: `python lab.py "Hola" --vegades 1 --temperature 0 --seed 1 --top_k 5 --top_p 0.9` ha de mostrar entre les opcions `seed`, `top_k` i `top_p`.
2. Deseu aquest prompt en una variable de PowerShell:

   ```powershell
   $prompt = "Digues un emoji. Respon només amb l'emoji."
   ```

3. Executeu cada configuració (15 repeticions i sense llavor, així cada repetició pot donar un resultat diferent). Fixeu-vos que cada configuració canvia **una sola cosa** respecte de la referència (A), tret de D i E, que comparteixen la temperatura alta:

   ```powershell
   # Configuració A (referència: sense filtres)
   python lab.py $prompt --vegades 15 --temperature 1 --top_k 0 --top_p 1
   # Configuració B (només top_k)
   python lab.py $prompt --vegades 15 --temperature 1 --top_k 2 --top_p 1
   # Configuració C (només top_p)
   python lab.py $prompt --vegades 15 --temperature 1 --top_k 0 --top_p 0.3
   # Configuració D (temperatura 2.5 sense filtres)
   python lab.py $prompt --vegades 15 --temperature 2.5 --top_k 0 --top_p 1
   # Configuració E (temperatura 2.5 amb els filtres per defecte)
   python lab.py $prompt --vegades 15 --temperature 2.5 --top_k 64 --top_p 0.95
   ```

4. A cada fila de la taula, compteu **quants emojis diferents** han sortit de les 15 respostes.

| Configuració | temperature | top_k | top_p | Emojis diferents (de 15) |
| :- | :- | :- | :- | :- |
| A (referència) | 1 | 0 | 1 | 3|
| B | 1 | 2 | 1 | 2|
| C | 1 | 0 | 0.3 | 1|
| D | 2.5 | 0 | 1 | 10|
| E | 2.5 | 64 | 0.95 | 4|

**Emojis obtinguts:**
- A: 😊 ×10, 😂 ×3, 😄 ×2
- B: 😊 ×10, 😂 ×5
- C: 😊 ×15
- D: 🤔 😊 👍 🔥 🤷‍♀️ 🥳 😂 ☀️ ❤️ 🫠
- E: 😊 😂 👍 😄

## Preguntes

1. Ordeneu A, B i C de més a menys varietat. Per què `top_k` 2 i `top_p` 0.3 redueixen el nombre d'emojis diferents?

   **Resposta:** De més a menys varietat: A (3 emojis diferents), B (2) i C (1). Els filtres treuen candidats i només deixen els més probables. Amb `top_k 2` només queden els 2 emojis més probables, i per això en van sortir exactament 2 (😊 i 😂). Amb `top_p 0.3` només queden els candidats que sumen el 30 % de la probabilitat, i com que 😊 ja és molt probable, és l'únic que queda: va sortir les 15 vegades.

2. Quin valor de `top_k` hauria de tenir la configuració B perquè el model es comportés com si la temperatura fos 0? Per què?

   **Resposta:** `top_k` 1, perquè així només queda el candidat més probable i el model sempre l'ha de triar, igual que amb temperatura 0.

3. Compareu les configuracions D i E. Quants emojis diferents surten a cada una? Quin és l'emoji més inesperat o amb menys sentit com a resposta, i a quina configuració ha aparegut? Per què `top_k` i `top_p` ajuden a evitar respostes sense sentit quan la temperatura és alta?

   **Resposta:** A la configuració D van sortir més emojis diferents que a la E (6 contra 4). L'emoji més inesperat va ser 🤪, que va sortir a la configuració D. Els filtres `top_k` i `top_p` ajuden perquè treuen els candidats menys probables. La temperatura alta dona més oportunitats als candidats poc probables, però si els filtres ja els han tret abans, no poden sortir. Per això a la E, amb la mateixa temperatura, només van sortir emojis normals.

