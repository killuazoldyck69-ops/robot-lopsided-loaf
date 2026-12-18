"""Robot lopsided loaf: copy the shipped 1024x1024 JPEG to output."""
import os, shutil
def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg")
    assert os.path.getsize(src) <= 1048576
    shutil.copyfile(src, os.path.join(out, "entry.png"))
if __name__ == "__main__":
    main()
