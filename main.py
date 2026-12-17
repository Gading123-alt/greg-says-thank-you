import os

LINE = (
    "I hold your season finale hostage at 11:58 until you change "
    "\"password123\" — Greg next door has streamed off me since "
    "2019, and he at least says thank you nightly."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
