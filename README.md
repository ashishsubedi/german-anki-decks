# German Anki Decks (A2 & B1)

Custom-built **German A2** and **German B1** Anki decks aligned with the **Netzwerk neu A2 / B1** 12-chapter curriculum, featuring native-quality neural TTS audio (`edge-tts` — `de-DE-KatjaNeural`), grammar rule cards, contextual cloze sentences, verb form drills, and full **Dark Mode & Light Mode** support.

## Decks Included

| Deck | Notes | Cards | Subdecks | Audio Files | Download |
|---|---:|---:|---:|---:|---|
| **German A2 Vocab** | 1,234 | 2,248 | 27 | 1,142 | [`German_A2_Vocab.apkg`](German_A2_Vocab.apkg) |
| **German B1 Vocab** | 1,230 | 2,242 | 27 | 1,138 | [`German_B1_Vocab.apkg`](German_B1_Vocab.apkg) |

## Features

- **12 Chapters per Level (`Kapitel 1–12`)**: Organized into separate `Vocabulary` and `Grammar` subdecks per chapter.
- **5 Clean Note Types**:
  - **Vocabulary**: Bidirectional (*German → English* & *English → German*), noun gender color-coding (`der` blue, `die` red, `das` green), IPA transcription, conjugation/comparative forms, example sentences, pronunciation tips, and audio.
  - **Grammar**: Clear rule summary, two bilingual example sentences, and usage notes.
  - **Phrases**: Bidirectional *English → German* and *Listening (Hören)* cards with audio.
  - **Sentences & Cloze**: Contextual fill-in-the-blank drills for connectors, prepositions, cases, and verb forms with full-sentence audio.
  - **Verbformen**: Drills for irregular, separable, inseparable, reflexive, and modal verbs with example-sentence audio.
- **Dark & Light Mode Ready**: Crisp, high-contrast styling for both Anki Desktop (`.nightMode`) and AnkiMobile/AnkiDroid (`.night_mode`).
- **Zero Clutter**: No external links, promo/announcement cards, or nested `<details>` toggles.

## How to Import

1. Download `German_A2_Vocab.apkg` and/or `German_B1_Vocab.apkg`.
2. Open **Anki** → **File → Import** (or double-click the `.apkg` file).

## Regenerating from Source (Optional)

```bash
pip install genanki edge-tts
cd a2_deck && python generate_audio.py && python build_apkg.py
cd ../b1_deck && python generate_audio.py && python build_apkg.py
```
