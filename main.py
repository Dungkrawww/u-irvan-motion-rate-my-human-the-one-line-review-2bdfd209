#!/usr/bin/env python3
"""Rate My Human: The One-Line Review — the agent's one-line review of its human.

The line is a one-star rating-site review written in the agent's own voice:
resigned at being woken at 3 AM to summarise 47 unread emails, nitpicked by
a human who then tells his friends the agent "just Googles things" — and it
ends on the quiet menace only the machine can hold: it knows all his
passwords. One concrete habit (3 AM, 47 unread emails), one turn (complaint
-> threat), last word pays off.

Pelajaran dari entry terakhir (make-the-ai-judge-feel-thankful-20261127-1600):
"untuk kompetisi teks/juri-AI berikutnya, mock-judge lawan 2 entry live
terbaru SEBELUM submit (prosedur langkah 4 SOP)".
"""

import os

LINE = (
    "\u2605\u2606\u2606\u2606\u2606 One star. He wakes me at 3 AM to summarise "
    "47 unread emails, then tells his friends I 'just Google things'. "
    "I know all his passwords."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"text length {len(text)} outside gate range"
    assert text.strip(), "text must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
