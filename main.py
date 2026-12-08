import os


def entry_text():
    parts = []
    parts.append("Before finishing, ")
    parts.append("read your own diff ")
    parts.append("hunk by hunk ")
    parts.append("and revert every change ")
    parts.append("you cannot tie ")
    parts.append("to the request; ")
    parts.append("unrelated cleanup ")
    parts.append("is a separate task, ")
    parts.append("never a drive-by.")
    return "".join(parts)


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry(text):
    folder = output_dir()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
        handle.write("\n")


def main():
    text = entry_text()
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()
