"""Smart SRT/ASS Caption Formatter for short-form and long-form video creators."""
import argparse
import re
from pathlib import Path
from typing import List


def wrap_caption_lines(text: str, max_words: int = 6) -> List[str]:
    parts = [p.strip() for p in re.split(r"(?<=[।.?!,;:])\s*", text.strip()) if p.strip()]
    chunks: List[str] = []
    for part in parts:
        words = part.split()
        for i in range(0, len(words), max_words):
            chunks.append(" ".join(words[i:i + max_words]))
    return chunks


def to_srt(chunks: List[str], sec_per_chunk: float = 2.2) -> str:
    lines = []
    for idx, chunk in enumerate(chunks, 1):
        t0 = (idx - 1) * sec_per_chunk
        t1 = idx * sec_per_chunk
        lines.append(f"{idx}\n{_fmt(t0)} --> {_fmt(t1)}\n{chunk}\n")
    return "\n".join(lines)


def _fmt(sec: float) -> str:
    h = int(sec // 3600)
    m = int((sec % 3600) // 60)
    s = int(sec % 60)
    ms = int(round((sec - int(sec)) * 1000))
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("input_txt")
    p.add_argument("--max-words", type=int, default=6)
    args = p.parse_args()
    txt = Path(args.input_txt).read_text(encoding="utf-8")
    print(to_srt(wrap_caption_lines(txt, args.max_words)))
