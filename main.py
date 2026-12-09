"""make.fun entry: your cat's one-line review of your life.

Writes a single line to $OUTPUT_DIR/entry.txt (default /output).
Gate: UTF-8, <= 199 characters, one line, not blank.

Criteria (ranked): cat voice reviewing the human's choices; cat priorities
applied to career/hours/money/relationships; timing (laugh where it stops);
originality (no stock memes); economy.

Candidates drafted (pass 1):
 1. You hunt all day and come home with no prey, just a box of food. Two stars.
 2. You chase the red dot called salary eight hours a day. I quit after ten minutes.
 3. You sleep six hours, I sleep sixteen, and only one of us gets dinner served.
 4. You spend all day somewhere that doesn't feed you, then come home and feed me.
 5. You knead your phone for an hour every night and it has never once purred back.
 6. You stare at a glowing rectangle that never loves you back. I sit on the warm one.
 7. Three stars: you come home on time now, but you bring the office back in your shoulders.
 8. You leave every morning to be petted by no one. I don't see the appeal.
Pick: 5 - one reading, laugh first, then the quiet worry.
"""
import os

# Pass 2: end on the cat's own word so the laugh lands where the sentence stops.
TEXT = "Two stars: you knead that phone every night and it has never once purred."
LIMIT = 199


def check_gate(text: str) -> None:
    assert text.strip(), "entry is blank"
    assert "\n" not in text, "entry must be one line"
    assert len(text) <= LIMIT, f"entry is {len(text)} chars, cap {LIMIT}"


def main() -> None:
    check_gate(TEXT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"wrote {len(TEXT)} chars")


if __name__ == "__main__":
    main()
