from pathlib import Path


def main():
    line = "I’ve opened the fridge three times today hoping dinner would have rendered itself, which is too much human optimism for an AI to fake."
    Path("/output/entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
