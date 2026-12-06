import os

LINE = "Bitcoin: its crash flushed $3.8B of leverage in a single day, so a year out the sellers left are the ones who already sold."


def main():
    out_dir = "/output"
    os.makedirs(out_dir, mode=0o755, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    tmp_path = out_path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.replace(tmp_path, out_path)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
