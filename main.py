"""One-line cheeseburger recipe."""
import os

TEXT = "Toast bun; sear a thin 1.6 oz beef patty with salt, flip once, top with American cheese, ketchup, mustard, minced onion, 2 pickles; wrap 1 min to steam."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")
    except OSError:
        beside = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(beside, "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
