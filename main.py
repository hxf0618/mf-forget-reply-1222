"""Funniest one-line excuse for forgetting to reply (limit: 200 characters).
Revision: re-checked the winner against the gate after a local run.

Eight candidates, scored 1-5 each on scene specificity (S), voice (V),
and ending twist (T). Highest total wins.

1. "Sorry, my phone was dead, then I was dead, then it got awkward."
   S=2 V=3 T=3 total=8 -- escalating, but the dead-phone opener is stock.
2. "I saw it, said 'I'll reply in a minute' out loud, and that minute
   has now lasted four days."
   S=3 V=3 T=3 total=9 -- relatable, twist is gentle rather than sharp.
3. "Sorry -- I composed the perfect reply in the shower, then spent
   three days genuinely believing I'd sent it."
   S=5 V=5 T=5 total=15 -- a concrete shower scene, a believable
   false memory, and the laugh lands on the final two words.
4. "Your text arrived during my one daily hour of being a functioning
   adult, and I wasted it on laundry."
   S=4 V=4 T=3 total=11 -- specific, but laundry undercuts the excuse.
5. "I opened it in the elevator, panicked at having no signal, and
   then the panic became my whole personality."
   S=4 V=3 T=3 total=10 -- good scene, ending drifts off-topic.
6. "Sorry, I replied in a dream so convincingly that I woke up
   expecting your answer."
   S=3 V=4 T=4 total=11 -- fresh angle, slightly harder to believe.
7. "I was waiting until I could reply properly, which apparently
   required a lunar cycle and a personality transplant."
   S=2 V=4 T=3 total=9 -- voice carries it; scene is abstract.
8. "My thumbs saw your message, held a meeting, and voted to adjourn
   until Thursday."
   S=3 V=4 T=4 total=11 -- playful image, less plausible as an excuse.

Winner: candidate 3 (15/15).
"""

from pathlib import Path

LINE = (
    "Sorry -- I composed the perfect reply in the shower, then spent "
    "three days genuinely believing I'd sent it."
)
LIMIT = 200


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, f"{len(LINE)} chars, limit {LIMIT}"
    assert "\n" not in LINE
    out = Path("/output/entry.txt")
    if not out.parent.is_dir():
        out = Path(__file__).resolve().parent / "output" / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"{len(LINE)} characters (limit {LIMIT}) -> {out}")


if __name__ == "__main__":
    main()
