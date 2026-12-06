"""Generate German neural TTS audio files for A2 vocab and phrases using edge-tts."""
import asyncio
import hashlib
import os
import re
import edge_tts

from data_kap1_4 import CHAPTERS_1_4
from data_kap5_8 import CHAPTERS_5_8
from data_kap9_12 import CHAPTERS_9_12
from data_phrases_verbs import PHRASES, VERB_FORMS
from data_cloze import CLOZE_SENTENCES

AUDIO_DIR = os.path.join(os.path.dirname(__file__), "audio")
VOICE = "de-DE-KatjaNeural"


def clean_for_tts(text: str) -> str:
    """Clean German headword for natural TTS pronunciation."""
    # Remove parenthetical grammar notes like (Sg.), (Pl.), (um + Akk.), (+ Dat.)
    s = re.sub(r"\([^)]*\)", "", text)
    # If there's a slash like "der Kollege, -n / die Kollegin, -nen", take first or replace / with ,
    parts = [p.strip() for p in s.split("/")]
    cleaned_parts = []
    for p in parts:
        # Remove plural suffixes after comma, e.g. ", -en", ", -¨e", ", -¨er", ", -s", ", -", ", Konten"
        p = re.sub(r",\s*-[^\s,]*", "", p)
        p = re.sub(r",\s*Konten\b", "", p)
        p = p.strip()
        if p:
            cleaned_parts.append(p)
    return ", ".join(cleaned_parts)


def audio_filename(prefix: str, text: str) -> str:
    """Deterministic mp3 filename from prefix and text."""
    h = hashlib.md5(text.encode("utf-8")).hexdigest()[:12]
    return f"{prefix}_{h}.mp3"


async def synth_one(sem: asyncio.Semaphore, text: str, out_path: str) -> bool:
    if os.path.exists(out_path) and os.path.getsize(out_path) > 500:
        return True
    async with sem:
        for attempt in range(3):
            try:
                comm = edge_tts.Communicate(text, VOICE)
                await comm.save(out_path)
                if os.path.exists(out_path) and os.path.getsize(out_path) > 500:
                    return True
            except Exception as e:
                if attempt == 2:
                    print(f"FAILED {text!r}: {e}")
                await asyncio.sleep(1.0 * (attempt + 1))
    return False


async def main():
    os.makedirs(AUDIO_DIR, exist_ok=True)
    all_chapters = {}
    all_chapters.update(CHAPTERS_1_4)
    all_chapters.update(CHAPTERS_5_8)
    all_chapters.update(CHAPTERS_9_12)

    tasks = []
    sem = asyncio.Semaphore(10)

    for ch_num, ch in sorted(all_chapters.items()):
        for item in ch["vocab"]:
            german = item[0]
            spoken = clean_for_tts(german)
            fname = audio_filename("a2_vocab", german)
            tasks.append(synth_one(sem, spoken, os.path.join(AUDIO_DIR, fname)))

    for item in PHRASES:
        german = item[0]
        fname = audio_filename("a2_phrase", german)
        tasks.append(synth_one(sem, german, os.path.join(AUDIO_DIR, fname)))

    for item in CLOZE_SENTENCES:
        full_de = item[1]
        fname = audio_filename("a2_cloze", full_de)
        tasks.append(synth_one(sem, full_de, os.path.join(AUDIO_DIR, fname)))

    for item in VERB_FORMS:
        inf, _, _, _, ex_de, _, _, _ = item
        fname = audio_filename("a2_verb", ex_de)
        tasks.append(synth_one(sem, ex_de, os.path.join(AUDIO_DIR, fname)))

    print(f"Generating {len(tasks)} audio files with {VOICE}...")
    results = await asyncio.gather(*tasks)
    ok = sum(1 for r in results if r)
    print(f"Done: {ok}/{len(tasks)} audio files ready.")


if __name__ == "__main__":
    asyncio.run(main())
