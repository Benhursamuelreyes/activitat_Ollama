# Exercici 6: num_predict i tokens

**Objectiu:** entendre que el model compta en **tokens**, no en paraules, i que podem limitar la longitud de la resposta.

**Predicció (abans de començar):** si limiteu la resposta a 20 tokens, el model farà una resposta més curta o quedarà tallada?

**La vostra predicció:** Crec que el model donarà respostes més curtes, però completes: s'adaptarà al límit de tokens.

1. **Actualitzeu `lab.py`:** afegiu l'opció `--num_predict` (va dins d'`options` i només s'ha d'enviar si s'indica) i feu que, després de cada resposta, l'script imprimeixi el nombre de tokens generats (el camp `eval_count` de la resposta d'Ollama). **Comproveu** que el valor surt després de cada resposta: `python lab.py "Hola" --vegades 1 --temperature 0 --seed 1 --num_predict 10` ha de mostrar `seed` i `num_predict` entre les opcions i, després de la resposta, els tokens generats.
2. Feu aquest prompt amb temperatura 0 i tres límits de tokens diferents: 20, 200 i sense límit (`-1`):

   ```powershell
   $prompt = "Explica què és una xarxa neuronal."
   python lab.py $prompt --vegades 1 --temperature 0 --num_predict 20
   python lab.py $prompt --vegades 1 --temperature 0 --num_predict 200
   python lab.py $prompt --vegades 1 --temperature 0 --num_predict -1
   ```

3. A cada resposta, compareu el nombre de tokens generats (`eval_count`) amb el nombre de paraules de la resposta.

| `num_predict` | Tokens generats | Paraules | Com acaba? |
| :- | :- | :- | :- |
| 20 | 20 | 11 | Tallada: «…de la manera» |
| 200 | 200 | unes 110 | Tallada: «…que representa la» |
| -1 | 1135 | ___ | Completa |


## Preguntes

1. Què passa amb la resposta quan `num_predict` és 20?

   **Resposta:** Amb `num_predict` 20, la resposta es talla i ni tan sols acaba la frase: «D'acord, intentaré explicar-te què és una xarxa neuronal de la manera». El model genera exactament 20 tokens i s'atura, encara que no hagi acabat.

2. Compareu el començament de la resposta amb `num_predict` 200 i sense límit. El model «sap» que té un límit o simplement es talla? Com aconseguiríeu una resposta curta però completa?

   **Resposta:**El model no sap que té un límit: escriu com sempre i Ollama el talla. Es veu perquè el començament de la resposta amb 200 tokens i sense límit és idèntic. Per aconseguir una resposta curta però completa, li demanaria al prompt que fos breu, per exemple «Respon en dues frases» o «Respon en menys de 50 paraules», perquè el model no sap comptar tokens. A més, podria deixar `num_predict` com a seguretat per si s'allarga massa.

3. El valor d'`eval_count` coincideix amb el nombre de paraules? Per què creieu que no?

   **Resposta:** No coincideix: amb 20 tokens van sortir 11 paraules. Un token no sempre és una paraula sencera: pot ser una paraula, un tros de paraula, un número, un signe de puntuació, un espai o símbols com `**`. A més, el vocabulari de tokens del model s'ha creat sobretot amb textos en anglès, i per això les paraules en català sovint es divideixen en més trossos que les angleses. Per tant, en català es gasten més tokens per paraula.

4. En quin cas us interessaria limitar els tokens d'una resposta (cost, temps, interfície)?

   **Resposta:** Per exemple, en un xatbot com ChatGPT o en una aplicació de rol amb personatges ficticis que fa servir una API de pagament. Aquestes API cobren per cada token generat, així que limitar els tokens serveix per controlar el cost. També fa que les respostes arribin abans, perquè com més tokens, més temps triga el model. I depenent de la tasca, una resposta curta pot ser suficient i més còmoda de llegir a la pantalla.