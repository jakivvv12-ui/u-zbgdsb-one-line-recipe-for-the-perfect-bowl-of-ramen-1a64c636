import os

ENTRY = (
    "Simmer pork bones and ginger 8 hours, season with soy tare and black "
    "garlic oil, add noodles boiled 90 seconds, top with chashu, ajitama "
    "and scallions, and warm the bowl so the broth stays silky."
)


def main() -> None:
    text = " ".join(ENTRY.split())
    assert 1 <= len(text) <= 200, len(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
