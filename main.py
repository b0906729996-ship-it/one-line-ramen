import os
import sys

ENTRY = "Simmer 500ml chicken stock, ginger, garlic 5 min, boil 90g noodles 2 min, whisk 1 tbsp miso, 1 tsp soy, 1 tsp sesame oil with noodle water in bowl, add broth, top 6-min egg, scallions, chili crisp."


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
    except OSError:
        # Local fallback when /output is not writable (e.g. Windows dev run).
        out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
