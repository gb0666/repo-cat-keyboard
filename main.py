import os
import shutil

def main():
    # One-frame 1024x1024 cat-on-keyboard picture ships in this repo.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))

if __name__ == "__main__":
    main()
