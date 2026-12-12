import os
LINE = "Restart required to install updates. Your 40 unsaved tabs are about to die for a security patch you didn't ask for — save them now, or hold a small funeral later."
def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
if __name__ == "__main__":
    main()
