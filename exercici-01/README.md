# Exercici 1: la temperatura

**Objectiu:** veure que amb temperatura 0 el model és previsible (però no per això encerta), que a mesura que puja les respostes es fan més variades i que la temperatura no canvia res quan la pregunta només té una resposta correcta.

**Predicció (abans de començar):** què creieu que passarà amb les respostes quan pugeu la temperatura?

**La vostra predicció:** No ho sé

## Primera prova: una paraula

1. Inicieu el model i fixeu la temperatura a 0:

   ```
   ollama run gemma3:4b
   >>> /set parameter temperature 0
   ```

2. Escriviu aquest prompt, llegiu la resposta, anoteu-la a la **taula 1** i feu `/clear`. Repetiu-ho fins a tenir **3 respostes** (una a cada columna):

   ```
   Digues una paraula en català de més de 10 lletres. Respon només amb la paraula.
   ```

3. Repetiu el pas 2 amb `/set parameter temperature 0.8` i, després, amb `/set parameter temperature 1.5`. Cada temperatura és una fila de la taula.

**Taula 1: la paraula**

| Temperatura | Resposta 1 | Resposta 2 | Resposta 3 |
| :- | :- | :- | :- |
| 0 |Estratègia |Estratègia |Estratègia |
| 0.8 |Estratègia |Entremet |Il·lusió |
| 1.5 |Estratègia |Odisseu |Resistència |

## Segona prova: una pregunta amb una sola resposta

4. Feu el mateix que a la primera prova (3 respostes per temperatura, amb `/clear` entre cadascuna), però només amb les temperatures 0 i 1.5 i amb aquest altre prompt. Comenceu per la temperatura 0: torneu-la a fixar amb `/set parameter temperature 0`, perquè ara la teniu a 1.5. Anoteu les respostes a la **taula 2**, encara que sembli que sempre sortirà el mateix: és justament el que voleu comprovar:

   ```
   Quina és la capital de França? Respon només amb el nom.
   ```

**Taula 2: la capital de França**

| Temperatura | Resposta 1 | Resposta 2 | Resposta 3 |
| :- | :- | :- | :- |
| 0 |París |París |París |
| 1.5 |París |París |París |

## Preguntes

1. Mireu la taula 1. Les tres respostes amb temperatura 0 són iguals? Per què? Compteu les lletres de la paraula: en té més de 10? Que sempre surti la mateixa paraula vol dir que sigui correcta?

   **Resposta:** Sí, les tres respostes són iguals perquè amb temperatura 0 el model tria sempre el token més probable, i per això és determinista. "Estratègia" té exactament 10 lletres, no més de 10, així que no compleix la condició. Que surti sempre la mateixa paraula no vol dir que sigui correcta: el model és previsible, però s'equivoca igual cada vegada.

2. Què passa quan pugeu la temperatura? Surten paraules diferents? N'hi ha alguna que no tingui més de 10 lletres o que no sembli una paraula real?

   **Resposta:** En pujar la temperatura surten paraules diferents. Moltes no compleixen la condició: "Entremet" (8), "Il·lusió" (7) i "Odisseu" (7) tenen menys d'11 lletres. "Odisseu" és un nom propi i "Entremet" no és la forma catalana correcta (seria "entremès"). Només "Resistència" (11 lletres) és correcta. Amb més temperatura hi ha més varietat, però també més errors.

3. Mireu la taula 2. Les respostes sobre la capital canvien tant com les de la paraula quan puja la temperatura? Per què creieu que la temperatura hi té tan poc efecte? (Pista: quantes respostes correctes té cada pregunta? La temperatura només dona varietat quan el model dubta entre diverses opcions.)

   **Resposta:** No. A la taula 2 sempre surt "París", tant amb temperatura 0 com amb 1.5, mentre que a la taula 1 la paraula canviava gairebé a cada resposta. La diferència és que la pregunta de la capital només té una resposta correcta: el model està tan segur de "París" que les altres opcions tenen una probabilitat gairebé nul·la, i pujar la temperatura no les fa prou probables per sortir. En canvi, hi ha moltes paraules catalanes llargues, així que el model dubta entre moltes opcions i la temperatura sí que hi té efecte.

4. Amb les vostres paraules: què fa el paràmetre `temperature`?

   **Resposta:** La temperatura controla quanta aleatorietat fa servir el model quan tria la paraula següent. Amb temperatura 0 tria sempre la més probable: és previsible però no necessàriament correcte. Amb temperatura alta, les opcions menys probables tenen més possibilitats de sortir: hi ha més varietat i creativitat, però també més errors. No fa el model més intel·ligent; només canvia com tria entre les opcions que ja té.

