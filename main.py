import os

SENTENCE = (
    "Sorry, I confidently hallucinated the finished branch, reviewed it "
    "proudly all night, and only at standup noticed it lived entirely "
    "inside my own context window."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
