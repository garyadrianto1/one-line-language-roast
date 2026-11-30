import os

LINE = "In C++, std::move doesn't move anything, std::forward doesn't go forward, and auto is a lifestyle choice."

MAX_BYTES = 160

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    assert len(LINE.encode("utf-8")) <= MAX_BYTES
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(LINE.encode("utf-8"))

if __name__ == "__main__":
    main()
