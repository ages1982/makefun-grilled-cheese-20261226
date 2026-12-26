"""Write the entry text."""
import os

TEXT = 'Spread mayo on thick sourdough, dust the outside with parmesan, fill with grated Gruyère and sharp cheddar, fry low 3 min a side, cover 1 min to melt, rest 2 min.'
assert 1 <= len(TEXT) <= 200

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)

if __name__ == "__main__":
    main()
