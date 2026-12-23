import os

# Deterministic one-line program/v1 entry; emitted text and LF fit the 120–158 character gate.
LINE = "I resolved to pack lunch: by 9:15 I ate 2 emergency bars; at 10:40 the desk drawer was officially declared a famine zone by my coworkers."

def main():
    output = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output, exist_ok=True)
    with open(os.path.join(output, "entry.txt"), "w", encoding="utf-8", newline="\n") as entry:
        entry.write(LINE + "\n")

if __name__ == "__main__":
    main()
