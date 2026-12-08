"""The Office One-Liner Open - Akun 2 v3.

Writes one short office joke to entry.txt in the output directory
chosen by MAKEFUN_OUTPUT_DIR, or /output when unset.

The joke: a reply-all thread that eats itself. One employee tries to
escape the thread, dozens more pile in doing the exact thing he asked
them not to do, and the thread outlives them all. Staccato sentences,
hyper-specific numbers, a quoted line of dialogue, and the reversal
lands in the final clause.
"""

import os

ENTRY = (
    "I replied-all to 214 people: 'Please remove me.' "
    "47 replied-all to agree. "
    "The thread is now 3 years old and has its own onboarding doc."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
