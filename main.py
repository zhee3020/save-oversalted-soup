import os

ENTRY = """1. Ladle out 2 cups of salty broth; replace with 2 cups hot water. Taste.
2. Add 1 peeled potato in chunks and 1 tsp sugar; simmer 10 minutes, then remove potato.
3. Stir in 1 tbsp lemon juice or vinegar and 2 tbsp cream or coconut milk.
4. Add a handful of unsalted cooked rice or noodles; simmer 3 minutes. Taste again before serving.
Why it works: dilution lowers salt concentration, while acid, fat, and starch soften how salty each spoonful tastes."""


def validate(text):
    assert text.strip(), "entry must not be blank"
    assert 1 <= len(text) <= 780, "entry must be 1-780 characters"
    assert len(text.split()) <= 120, "entry must be at most 120 words"


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
