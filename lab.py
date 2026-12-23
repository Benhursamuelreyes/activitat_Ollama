import argparse
import ollama
import sys

def main():
    parser = argparse.ArgumentParser(description="Genera text amb el model gemma3:4b.")

    parser.add_argument("prompt", type=str, help="El prompt a generar.")
    parser.add_argument("--vegades", type=int, default=5, help="Número de vegades a generar el prompt.")
    parser.add_argument("--temperature", type=float, default=1.0, help="Temperatura per a la generació.")
    parser.add_argument("--seed", type=int, default=None, help="Llavor per a la generació.")
    parser.add_argument("--top_k", type=int, default=None, help="top_k value")
    parser.add_argument("--top_p", type=float, default=None, help="top_p value")
    parser.add_argument("--num_predict", type=int, default=None, help="num_predict value")

    if len(sys.argv) == 1:
        parser.print_help()
        sys.exit(0)

    args = parser.parse_args()

    print(f"Prompt: {args.prompt}")
    print(f"vegades: {args.vegades}")
    print(f"temperature: {args.temperature}")

    if args.seed is not None:
        print(f"seed: {args.seed}")

    if args.top_k is not None:
        print(f"top_k: {args.top_k}")

    if args.top_p is not None:
        print(f"top_p: {args.top_p}")

    if args.num_predict is not None:
        print(f"num_predict: {args.num_predict}")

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

    for i in range(args.vegades):
        try:
            r = ollama.generate(model="gemma3:4b", prompt=args.prompt, options=options)
            print(f"{i+1}. {r['response'].strip()}")
            print(f"tokens generats: {r['eval_count']}")
        except Exception as e:
            print(f"Error generant: {e}")

if __name__ == "__main__":
    main()