import os

ENTRY = (
    "When the Wi-Fi dies, I hold a candlelit funeral for the group chat "
    "around the router's last blinking light, then make everyone play "
    "charades until someone's data plan volunteers as tribute."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
