import os

ENTRY = "I saved my last 12% for your ex's 'u up?' text, Dan, then died on purpose rather than watch you reply 'always.'"

def main():
    for folder in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "output"):
        if not folder:
            continue
        try:
            os.makedirs(folder, exist_ok=True)
            with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(ENTRY + "\n")
        except OSError:
            pass

if __name__ == "__main__":
    main()
