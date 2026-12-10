import os

ENTRY = """Hey,

I know that sick, stomach-drop feeling, and how you keep refreshing the chart like it might apologise and give the money back, checking your balance at 2 a.m. and doing maths you already know by heart. It won't, and that doesn't make you stupid. It makes this your first real lesson, the expensive kind nobody learns from a thread.

Mine taught me one thing: size every bet so a mistake is tuition, not rent. Small enough to survive, learn, and still think clearly tomorrow.

You're not behind, and you're not out. You're just steadier now than you were yesterday. Keep the lesson, let the shame go, and take the next step slowly.

I'm here.
"""


def main():
    if not ENTRY.strip() or not 1 <= len(ENTRY) <= 700:
        raise ValueError("entry must be 1-700 characters")
    ENTRY.encode("utf-8")  # fail early if the text is not valid UTF-8
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
