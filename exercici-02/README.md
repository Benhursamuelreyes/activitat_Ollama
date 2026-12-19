# Exercici 2: automatitzar les proves generant un script amb el model

**Objectiu:** crear un script que automatitzi les proves de l'exercici 1: repeteix un prompt les vegades que vulgueu, amb la temperatura que li indiqueu, sense haver d'escriure `/clear`. L'script **no l'heu d'escriure vosaltres**: us el generarà el model `gemma3:4b`. Així veureu fins on arriba un model petit escrivint codi i per què cal llegir-lo i provar-lo abans de fiar-se'n. Aquest script serà el vostre laboratori: als exercicis següents l'ampliareu amb nous paràmetres a mesura que els necessiteu.

**Predicció (abans de començar):** el primer codi que us doni el model funcionarà? Quants intents us caldran?

**La vostra predicció:** Crec que no funcionarà a la primera i que caldran uns quants intents

1. **Configureu l'entorn de Python.** Aquest exercici i els següents fan servir Python. No cal crear cap carpeta nova: feu-ho dins del mateix repositori. Només cal fer-ho un cop, amb Visual Studio Code:

   1. Obriu el repositori a VS Code (*File > Open Folder*). Cal tenir instal·lada l'extensió *Python* de Microsoft.
   2. Premeu `Ctrl+Shift+P`, escriviu `Python: Create Environment` i trieu-lo.
   3. Seleccioneu **Venv** i, després, l'intèrpret de Python que voleu fer servir. VS Code crea la carpeta `.venv`.
   4. Obriu un terminal nou (*Terminal > New Terminal*): l'entorn s'activa sol i veureu `(.venv)` al principi de la línia. Instal·leu la llibreria:

      ```powershell
      pip install ollama
      ```

2. Obriu un segon terminal a VS Code i inicieu el model (el mateix `gemma3:4b` de la Preparació, que també sap escriure codi):

   ```
   ollama run gemma3:4b
   ```

3. Demaneu-li l'script. No li doneu codi: expliqueu-li què ha de fer.

   **Què ha de fer l'script:**

   - El fitxer es diu `lab.py` i es crida així:

     ```powershell
     python lab.py "prompt" --vegades 5 --temperature 0.8
     ```

   - El prompt és obligatori (text). Si no s'indiquen, `--vegades` (enter) val 5 i `--temperature` (decimal) val 1.
   - Les opcions s'escriuen amb nom (`--vegades`, `--temperature`) i en qualsevol ordre. Així, més endavant, hi podrem afegir més opcions sense trencar res.
   - Si s'executa sense cap argument, no ha de fallar amb un error: ha de mostrar l'ajuda (l'ús i les opcions) i sortir.
   - Fa servir el model `gemma3:4b`.
   - Repeteix el prompt les vegades indicades amb crides independents (sense historial, així no cal `/clear`).
   - Primer imprimeix les opcions que fa servir i, després, cada resposta numerada.

   **Com demanar-ho al model:**

   - Digueu-li que faci servir `argparse`.
   - Doneu-li un exemple de sortida, perquè així el format surt igual cada cop:

     ```
     Prompt: Digues una paraula
     vegades: 3
     temperature: 0.8

     1. Algorisme
     2. Microprocessador
     3. Recursivitat
     ```

   - Demaneu-li que respongui **només amb el codi complet, en un sol bloc i sense explicacions**, perquè sigui fàcil de copiar.

   *Pista:* el model no coneix bé la llibreria d'Ollama. Digueu-li que ha de fer servir `ollama.generate(model=..., prompt=..., options={...})`, que **tots els paràmetres del model** (ara `temperature`; més endavant `seed`, `top_k`, `top_p`, `num_predict`...) han d'anar dins del diccionari `options` i no com a arguments directes de `generate`, i que el text de la resposta és a `r["response"]`. Remarqueu-li que `generate` **no retorna el text directament**, sinó un objecte amb diversos camps, i que cal agafar-ne només el camp `response` abans de netejar-lo i imprimir-lo.

4. Creeu el fitxer `lab.py` a VS Code, copieu-hi el codi que us doni el model i **llegiu-lo** abans d'executar-lo. No el corregiu a mà: si falla, copieu l'error al model i demaneu-li que el solucioni. Apunteu els intents i els errors (els necessitareu per a la pregunta 1) i enganxeu el prompt final a l'apartat «El vostre prompt final» del `README.md` de l'exercici.
5. Proveu-lo amb els prompts de l'exercici 1. Aquests exemples són per a PowerShell:

   ```powershell
   $promptParaula = "Digues una paraula en català de més de 10 lletres. Respon només amb la paraula."
   $promptCapital = "Quina és la capital de França? Respon només amb el nom."

   # Primera prova de l'exercici 1: 3 repeticions amb temperatura 0
   python lab.py $promptParaula --vegades 3 --temperature 0
   # El mateix amb temperatura 0.8
   python lab.py $promptParaula --vegades 3 --temperature 0.8
   # Segona prova de l'exercici 1: 3 repeticions amb temperatura 1.5
   python lab.py $promptCapital --vegades 3 --temperature 1.5
   ```

6. Compareu els resultats amb les taules de l'exercici 1. Amb temperatura 0, les repeticions haurien de donar la mateixa resposta. Atenció: la **primera** resposta pot ser diferent de les altres, perquè Ollama processa el prompt de manera lleugerament diferent la primera vegada. No és un error vostre: repetiu la sèrie i compareu les respostes següents.

## El vostre prompt final


```text
Escriu un script de Python anomenat lab.py que faci servir argparse i Què ha de fer: Es crida així: python lab.py "prompt" --vegades 5 --temperature 0.8; El prompt és un argument posicional obligatori (text); --vegades és un enter i per defecte val 5; --temperature és un decimal i per defecte val 1; Les opcions van amb nom i es poden escriure en qualsevol ordre; Si s'executa sense cap argument, ha de mostrar l'ajuda (parser.print_help()) i sortir sense error; Fa servir el model gemma3:4b; Repeteix el prompt les vegades indicades, amb crides independents (sense historial); Primer imprimeix les opcions que fa servir i després cada resposta numerada.

Com cridar Ollama (important, segueix-ho exactament):
... - Fes servir: r = ollama.generate(model="gemma3:4b", prompt=..., options={"temperature": ...})
... - Tots els paràmetres del model van DINS del diccionari options, mai com a arguments directes de generate.
... - generate NO retorna el text directament: retorna un objecte amb diversos camps. El text és a r["response"]. Agafa només
...  aquest camp, fes-li .strip() i imprimeix-lo.

Exemple de sortida:
Prompt: Digues una paraula
vegades: 3
temperature: 0.8

1. Algorisme
2. Microprocessador
3. Recursivitat

Respon només amb el codi complet, en un sol bloc i sense explicacions.
```

### segon prompt per a la correccio del primer

```text
import argparse
import ollama

def main():
    parser = argparse.ArgumentParser(description="Genera text amb el model gemma3:4b.")

    parser.add_argument("prompt", type=str, help="El prompt a generar.")
    parser.add_argument("--vegades", type=int, default=5, help="Número de vegades a generar el prompt.")
    parser.add_argument("--temperature", type=float, default=1.0, help="Temperatura per a la generació.")

    args = parser.parse_args()

    print(f"Prompt: {args.prompt}")
    print(f"vegades: {args.vegades}")
    print(f"temperature: {args.temperature}")

    for i in range(args.vegades):
        try:
            r = ollama.generate(model="gemma3:4b", prompt=args.prompt, options={"temperature": args.temperature})
            print(f"{i+1}. {r['response'].strip()}")
        except Exception as e:
            print(f"Error generant: {e}")
            
if __name__ == "__main__":
    main()

Té dos problemes:
1. Si l'executo sense arguments dona aquest error:
lab.py: error: the following arguments are required: prompt
Ha de mostrar l'ajuda completa i sortir sense error.
2. Falta una línia en blanc entre les opcions i les respostes.
Torna'm el codi complet en un sol bloc i sense explicacions.
```

```text
Tinc aquest lab.py:

import argparse
import ollama
import sys

def main():
    parser = argparse.ArgumentParser(description="Genera text amb el model gemma3:4b.")

    parser.add_argument("prompt", type=str, help="El prompt a generar.")
    parser.add_argument("--vegades", type=int, default=5, help="Número de vegades a generar el prompt.")
    parser.add_argument("--temperature", type=float, default=1.0, help="Temperatura per a la generació.")

    args = parser.parse_args()

    if len(sys.argv) == 1:
        parser.print_help()
        sys.exit(0)

    print(f"Prompt: {args.prompt}")
    print(f"vegades: {args.vegades}")
    print(f"temperature: {args.temperature}")
    print()

    for i in range(args.vegades):
        try:
            r = ollama.generate(model="gemma3:4b", prompt=args.prompt, options={"temperature": args.temperature})
            print(f"{i+1}. {r['response'].strip()}")
        except Exception as e:
            print(f"Error generant: {e}")

if __name__ == "__main__":
    main()

Hi ha un error: el bloc "if len(sys.argv) == 1:" (amb el print_help i el sys.exit)
està DESPRÉS de "args = parser.parse_args()", i per això no funciona: parse_args()
dona error abans d'arribar-hi. Mou aquest bloc de 3 línies perquè quedi
IMMEDIATAMENT ABANS de "args = parser.parse_args()". No canviïs res més.
Torna'm el codi complet en un sol bloc.

```

Deseu l'script `lab.py` a l'arrel del repositori (no en aquesta carpeta).

## Preguntes

1. Quants intents us han calgut? Quins errors ha comès el model (nom del model, paràmetres, lectura dels arguments...) i com els heu resolt?

   **Resposta:** els meus intents han estat 4. 
   - Intent 1. no mostrava l'ajuda en executar-lo sense arguments. Donava `error: the following arguments are required: prompt`
   - Intent 2. En demanar-li la correcció, va tornar exactament el mateix codi com si ho hagués arreglat
   - Intent 3. En el següent intent va posar la comprovació `if len(sys.argv) == 1` després de `parse_args()`, li vaig dir «abans», així que seguia fallant
   - Intent 4. Li vaig dir exactament quin bloc moure i on, i per fi va funcionar. El que sí que va fer bé des del principi: el nom del model, `options={...}` i `r["response"]`, gràcies a la pista de l'enunciat.

   Ho vaig resoldre provant l'script cada cop.

2. Heu llegit el codi abans d'executar-lo? Per què és important entendre el que s'executa a l'ordinador, encara que l'hagi escrit un model?

   **Resposta:** sí. he llegit el codi amb cada intent. 
- El model pot afirmar que ha corregit alguna cosa i no haver-ho fet. em va tornar el mateix codi. Si no ho llegeixes ni ho proves, t'ho creus.
- Si entregues o utilitzes codi, l'has d'entendre, ho hagi escrit qui ho hagi escrit. 
- Un codi pot «funcionar» i tot i així no fer el que vas demanar. l'script generava respostes, però no complia un requisit.
- Seguretat. Un script s'executa amb els teus permisos i podria esborrar arxius, connectar-se a internet o instal·lar coses. Si un model s'equivoca o l'han manipulat, el responsable del que s'executa al teu ordinador ets tu.