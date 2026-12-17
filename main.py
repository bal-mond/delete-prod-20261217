import os

# Polite one-line apology after deleting the production database by mistake.
ENTRY = (
    "Please forgive me: I deleted the production database by mistake, "
    "and I'm terribly sorry. May I help restore every last row, surrender "
    "my DELETE key, and make tea by way of thanks?"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
