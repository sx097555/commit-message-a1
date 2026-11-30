import os

ENTRY = "Revert Friday's 5pm 'quick fix': it hard-coded prod's DB host to localhost, and the only person who knew is on PTO until Wednesday"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
