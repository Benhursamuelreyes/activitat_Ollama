# Exercici 4: seed, repetir l'aleatorietat

**Objectiu:** descobrir que l'«aleatorietat» del model es pot controlar i reproduir.

**Predicció (abans de començar):** si repetiu el mateix prompt amb la mateixa llavor, creieu que sortirà exactament la mateixa resposta?

**La vostra predicció:** Crec que pot ser possible.

1. **Actualitzeu `lab.py`:** afegiu l'opció `--seed` (per exemple, `--seed 42`), que va dins d'`options` i només s'ha d'enviar si s'indica.
   - Per demanar-ho al model, feu `/bye`, torneu a executar `ollama run gemma3:4b` i enganxeu-hi el vostre `lab.py` escrivint abans «Tinc aquest script de Python, `lab.py`:». Demaneu-li només el canvi nou i que us torni el codi complet. Feu el mateix als exercicis següents.
   - **Comproveu** que l'script imprimeix la llavor entre les opcions i que tot el que ja funcionava continua funcionant: el model pot esborrar codi anterior.
2. Deseu aquest prompt en una variable de PowerShell i executeu-lo **3 vegades** amb temperatura alta i **sense** llavor (aleatòria). Anoteu els noms a la taula:

   ```powershell
   $prompt = "Inventa el nom d'un mòdul optatiu absurd d'un cicle formatiu de grau superior d'informàtica. Respon només amb el nom."
   python lab.py $prompt --vegades 3 --temperature 1.5
   ```

3. Repetiu-ho **amb** la llavor 42 i anoteu els noms a la taula. El número concret de la llavor no importa; el que compta és que sigui el mateix per repetir la resposta i diferent per canviar-la.

   ```powershell
   python lab.py $prompt --vegades 3 --temperature 1.5 --seed 42
   ```

   Si la primera resposta és diferent de les altres dues, repetiu la prova: a vegades la primera resposta d'una sèrie varia lleugerament (és un efecte numèric normal).

| Llavor (seed) | Nom 1 | Nom 2 | Nom 3 | Són iguals? |
| :- | :- | :- | :- | :- |
| Cap (aleatòria) | Simbiòtica de la Codi-Xènia | Simbiòtica Algorítmica Quàntica | Taxonomia de la Nostra Llum | No|
| 42 | Metafísica de la Memòria Binària | Metafísica de la Memòria Binària | Metafísica de la Memòria Binària | Sí|

**Nota:** amb la llavor 43 va sortir tres vegades «Quimica Fractal de la Memòria Cuàntica».

## Preguntes

1. Quan la llavor és la mateixa, els tres noms són iguals o diferents? Proveu ara una altra llavor (per exemple, `--seed 43`): surt el mateix nom?

   **Resposta:**  Amb la mateixa llavor, els tres noms són iguals. Amb la llavor 42 sempre va sortir «Metafísica de la Memòria Binària». Amb la llavor 43 va sortir un nom diferent, «Quimica Fractal de la Memòria Cuàntica», però també es va repetir les tres vegades. Per tant, la mateixa llavor repeteix la resposta i una altra llavor la canvia.

2. Penseu en una situació en què voldríeu obtenir exactament la mateixa resposta dues vegades (per exemple, per trobar un error en un programa). Quina?

   **Resposta:** Em serviria per trobar un error en un programa que fa servir el model. Sense llavor, podria tornar a veure l'error, però no seria fàcil, perquè cada vegada surt una resposta diferent. Amb la mateixa llavor, el mateix prompt i els mateixos paràmetres, puc repetir la resposta que fa fallar el programa, corregir el codi i comprovar que ja funciona.

3. Compareu els vostres noms amb els d'una altra persona de la classe que hagi fet servir la mateixa llavor. Són iguals? Per què creieu que pot passar?

   **Resposta:** No són iguals. Amb la llavor 42, a mi em va sortir «Metafísica de la Memòria Binària» i a l'altra persona, «Semàntica de les Ratlles de Miriades». Tots dos vam fer servir el mateix prompt, el mateix model i la mateixa temperatura, i a tots dos ens va sortir el mateix nom les tres vegades. Crec que la diferència pot ser perquè tenim ordinadors diferents (jo faig servir Linux amb Ollama 0.40.23), i els càlculs poden variar una mica segons el maquinari i la versió d'Ollama. La llavor repeteix la resposta al mateix ordinador, però no garanteix el mateix resultat en un altre.