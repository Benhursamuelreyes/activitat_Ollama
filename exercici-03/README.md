# Exercici 3: la temperatura depèn de la tasca

**Objectiu:** comprovar que no hi ha una temperatura «millor»: una tasca de precisió i una de creativitat necessiten valors diferents. També veureu que una temperatura baixa fa el model més consistent, però no el fa encertar més: si no sap fer una tasca, s'equivoca igualment.

**Predicció (abans de començar):** amb quina temperatura creieu que el model encertarà més una multiplicació? I amb quina proposarà noms més variats?

**La vostra predicció:** Crec que el model encertarà més la multiplicació amb temperatura 0, i que proposarà noms més variats amb la temperatura més alta.

**Script:** aquest exercici no necessita cap paràmetre nou: feu servir `lab.py` tal com el teniu.

1. Deseu els dos prompts en variables de PowerShell. El prompt A mesura la precisió (la resposta correcta és 337491) i el B, la creativitat:

   ```powershell
   $promptA = "Quant fa 487 × 693? Respon només amb el número."
   $promptB = "Dona'm 5 noms originals per a una cafeteria d'informàtics. Respon només amb els noms."
   ```

2. Executeu cada prompt **3 vegades** amb temperatura 0 i **3 vegades** amb temperatura 1.5, i completeu la taula:

   ```powershell
   python lab.py $promptA --vegades 3 --temperature 0
   python lab.py $promptA --vegades 3 --temperature 1.5
   python lab.py $promptB --vegades 3 --temperature 0
   python lab.py $promptB --vegades 3 --temperature 1.5
   ```

| Prompt | Temperatura 0 | Temperatura 1.5 |
| :- | :- | :- |
| A: 487 × 693 (quantes vegades ha encertat?) | 0 de 3 (337851, 337851, 337851)| 0 de 3 (337851, 337851, 337821)|
| B: noms de cafeteria (hi ha varietat? són repetits?) |  Cap varietat: 3 llistes idèntiques, 5 noms diferents| Molta varietat: 3 llistes diferents, 13 noms diferents|

**Nota:** la taula mostra la segona sèrie. Vaig fer una primera sèrie i els resultats van variar una mica: amb temperatura 0, la primera resposta va ser diferent de les altres dues. Amb temperatura 1.5, van sortir 8 noms diferents en lloc de 13.

## Preguntes

1. Amb quina temperatura funciona millor cada tasca? Per què?

   **Resposta:** Per a la tasca de creativitat funciona millor la temperatura 1.5, perquè van sortir 13 noms diferents, i amb temperatura 0 només 5. Per a la tasca de precisió no en serveix cap: el model va fallar totes les multiplicacions, tant amb 0 com amb 1.5. La temperatura canvia com el model tria entre les opcions que té, però no pot ensenyar-li a multiplicar.

2. Quina temperatura triaríeu per a un assistent de codi? I per un generador de noms de projectes o de startups tecnològiques? per a un generador d'idees per a un eslògan?

   **Resposta:** Per a un assistent de codi triaria 0, perquè vull respostes previsibles i un petit error pot fer que el programa no funcioni. Per a noms de startups triaria 1.5, perquè vull moltes idees diferents, com va passar amb els noms de la cafeteria. Per a eslògans triaria 1, perquè vull originalitat, però la frase s'ha d'entendre.


3. Amb temperatura 0, el model ha donat sempre la mateixa resposta al prompt A? Era correcta? Que una resposta sigui consistent vol dir que sigui correcta? Com resoldríeu aquest problema en una aplicació real?

   **Resposta:** Amb temperatura 0, a la segona sèrie sempre va sortir 337851. A la primera sèrie, la primera resposta va ser 337731 i les altres dues, 337851. Cap era correcta, perquè el resultat és 337491. Per tant, ser consistent no vol dir ser correcte: el model pot repetir sempre el mateix error. En una aplicació real, deixaria la multiplicació en mans d'un càlcul matemàtic fet amb codi, i no del model.