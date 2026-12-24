import argparse
import ollama
import sys

def main():
    parser = argparse.ArgumentParser(description="Genera text amb el model gemma3:4b.")

    parser.add_argument("prompt", nargs="?", default=None, help="El prompt a generar.")
    parser.add_argument("--vegades", type=int, default=5, help="Número de vegades a generar el prompt.")
    parser.add_argument("--temperature", type=float, default=1.0, help="Temperatura per a la generació.")
    parser.add_argument("--seed", type=int, default=None, help="Llavor per a la generació.")
    parser.add_argument("--top_k", type=int, default=None, help="top_k value")
    parser.add_argument("--top_p", type=float, default=None, help="top_p value")
    parser.add_argument("--num_predict", type=int, default=None, help="num_predict value")
    parser.add_argument("--model", type=str, default="gemma3:4b", help="El model a usar.")
    parser.add_argument("--num_ctx", type=int, default=None, help="num_ctx value")
    parser.add_argument("--fitxer", type=str, default=None, help="El camí d'un fitxer de text que conté el prompt.")

    if len(sys.argv) == 1:
        parser.print_help()
        sys.exit(0)

    args = parser.parse_args()

    if args.prompt is None and args.fitxer is None:
        parser.print_help()
        sys.exit(0)

    print(f"Prompt: {args.prompt}")
    print(f"vegades: {args.vegades}")
    print(f"temperature: {args.temperature}")
    print(f"model: {args.model}")

    if args.seed is not None:
        print(f"seed: {args.seed}")

    if args.top_k is not None:
        print(f"top_k: {args.top_k}")

    if args.top_p is not None:
        print(f"top_p: {args.top_p}")

    if args.num_predict is not None:
        print(f"num_predict: {args.num_predict}")

    if args.num_ctx is not None:
        print(f"num_ctx: {args.num_ctx}")

    if args.fitxer is not None:
        try:
            with open(args.fitxer, encoding="utf-8") as f:
                args.prompt = f.read()
            print(f"fitxer: {args.fitxer}")
        except Exception as e:
            print(f"Error al llegir el fitxer: {e}")
            sys.exit(1)

    print()

    options = {"temperature": args.temperature}
    if args.seed is not None:
        options["seed"] = args.seed
    if args.top_k is not None:
        options["top_k"] = args.top_k
    if args.top_p is not None:
        options["top_p"] = args.top_p
    if args.num_predict is not None:
        options["num_predict"] = args.num_predict
    if args.num_ctx is not None:
        options["num_ctx"] = args.num_ctx

    for i in range(args.vegades):
        try:
            r = ollama.generate(model=args.model, prompt=args.prompt, options=options)
            print(f"{i+1}. {r['response'].strip()}")
            print(f"tokens generats: {r['eval_count']}")
            if "prompt_eval_count" in r:
                print(f"prompt_eval_count: {r['prompt_eval_count']}")
            else:
                print(f"prompt_eval_count: 0")
        except Exception as e:
            print(f"Error generant: {e}")

if __name__ == "__main__":
    main()