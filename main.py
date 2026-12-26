import os

LINE = "Maya, that 12% was a lie. Your flashlight spent the last of me looking for my charger again."


def main():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(os.path.join(env_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join(os.getcwd(), "output", "entry.txt"))

    written = False
    for path in targets:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE)
            written = True
        except OSError:
            continue
    if not written:
        raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()
