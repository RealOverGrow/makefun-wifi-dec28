import os

LINE = "Sorry, at 99% I saw 'homework_REAL_final.docx' due at 9 a.m. and dropped it, so at 2:47 a.m. you finally emailed Mr. Chen the truth."

def main():
    assert LINE.isascii()
    assert 1 <= len(LINE) <= 175
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="ascii") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
