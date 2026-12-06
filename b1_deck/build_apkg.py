"""Build German_B1_Vocab.apkg with Dark & Light mode support, audio, and 27 subdecks."""
import hashlib
import importlib.util
import os
import genanki

# Load CSS and helper from a2_deck/build_apkg.py without shadowing b1_deck modules
_a2_spec = importlib.util.spec_from_file_location(
    "a2_build_apkg",
    os.path.join(os.path.dirname(__file__), "..", "a2_deck", "build_apkg.py"),
)
_a2_mod = importlib.util.module_from_spec(_a2_spec)
_a2_spec.loader.exec_module(_a2_mod)
VOCAB_CSS = _a2_mod.VOCAB_CSS
GRAMMAR_CSS = _a2_mod.GRAMMAR_CSS
PHRASE_CSS = _a2_mod.PHRASE_CSS
VERB_CSS = _a2_mod.VERB_CSS
CLOZE_CSS = _a2_mod.CLOZE_CSS
GENDER_SCRIPT = _a2_mod.GENDER_SCRIPT

from data_kap1_4 import CHAPTERS_1_4
from data_kap5_8 import CHAPTERS_5_8
from data_kap9_12 import CHAPTERS_9_12
from data_phrases_verbs import PHRASES, VERB_FORMS
from data_cloze import CLOZE_SENTENCES
from generate_audio import audio_filename, AUDIO_DIR

OUT_PATH = os.path.join(os.path.dirname(__file__), "..", "German_B1_Vocab.apkg")


def stable_id(seed: str) -> int:
    return int(hashlib.md5(seed.encode("utf-8")).hexdigest()[:8], 16) & 0x7FFFFFFF


VOCAB_MODEL = genanki.Model(
    stable_id("LG-Vocab-B1-v1"),
    "LG-Vocab B1",
    fields=[
        {"name": "German"}, {"name": "English"}, {"name": "Part_of_Speech"},
        {"name": "Conjugation_Forms"}, {"name": "Example_DE"}, {"name": "Example_EN"},
        {"name": "Example2_DE"}, {"name": "Example2_EN"},
        {"name": "Audio"}, {"name": "IPA"}, {"name": "Pronunciation_Tip"}, {"name": "Chapter"},
    ],
    templates=[
        {
            "name": "German → English",
            "qfmt": '<div class="chapter">{{Chapter}}</div>\n<div class="german-word">{{German}}</div>\n{{#IPA}}<div class="ipa">[{{IPA}}]</div>{{/IPA}}\n{{Audio}}\n' + GENDER_SCRIPT,
            "afmt": '{{FrontSide}}\n<hr>\n<div class="english">{{English}}</div>\n<div class="pos">{{Part_of_Speech}}</div>\n{{#Conjugation_Forms}}<div class="conj">{{Conjugation_Forms}}</div>{{/Conjugation_Forms}}\n<div class="example">\n  <div class="example-de">{{Example_DE}}</div>\n  <div class="example-en">{{Example_EN}}</div>\n</div>\n{{#Example2_DE}}\n<div class="example">\n  <div class="example-de">{{Example2_DE}}</div>\n  <div class="example-en">{{Example2_EN}}</div>\n</div>\n{{/Example2_DE}}\n{{#Pronunciation_Tip}}<div class="pron-tip">{{Pronunciation_Tip}}</div>{{/Pronunciation_Tip}}',
        },
        {
            "name": "English → German",
            "qfmt": '<div class="chapter">{{Chapter}}</div>\n<div class="english-word">{{English}}</div>\n<div class="pos">{{Part_of_Speech}}</div>',
            "afmt": '{{FrontSide}}\n<hr>\n<div class="german-word">{{German}}</div>\n{{#IPA}}<div class="ipa">[{{IPA}}]</div>{{/IPA}}\n{{Audio}}\n{{#Conjugation_Forms}}<div class="conj">{{Conjugation_Forms}}</div>{{/Conjugation_Forms}}\n<div class="example">\n  <div class="example-de">{{Example_DE}}</div>\n  <div class="example-en">{{Example_EN}}</div>\n</div>\n{{#Example2_DE}}\n<div class="example">\n  <div class="example-de">{{Example2_DE}}</div>\n  <div class="example-en">{{Example2_EN}}</div>\n</div>\n{{/Example2_DE}}\n{{#Pronunciation_Tip}}<div class="pron-tip">{{Pronunciation_Tip}}</div>{{/Pronunciation_Tip}}\n' + GENDER_SCRIPT,
        },
    ],
    css=VOCAB_CSS,
)

GRAMMAR_MODEL = genanki.Model(
    stable_id("LG-Grammar-B1-v1"),
    "LG-Grammar B1",
    fields=[
        {"name": "Chapter"}, {"name": "Question"}, {"name": "Rule"},
        {"name": "Example1_DE"}, {"name": "Example1_EN"},
        {"name": "Example2_DE"}, {"name": "Example2_EN"}, {"name": "Notes"},
    ],
    templates=[
        {
            "name": "Grammar Card",
            "qfmt": '<div class="chapter">{{Chapter}}</div>\n<div class="grammar-question">{{Question}}</div>',
            "afmt": '{{FrontSide}}\n<hr>\n<div class="rule">{{Rule}}</div>\n<div class="example">\n  <div class="example-de">{{Example1_DE}}</div>\n  <div class="example-en">{{Example1_EN}}</div>\n</div>\n{{#Example2_DE}}<div class="example">\n  <div class="example-de">{{Example2_DE}}</div>\n  <div class="example-en">{{Example2_EN}}</div>\n</div>{{/Example2_DE}}\n{{#Notes}}<div class="notes">{{Notes}}</div>{{/Notes}}',
        }
    ],
    css=GRAMMAR_CSS,
)

PHRASE_MODEL = genanki.Model(
    stable_id("LG-Phrase-B1-v1"),
    "LG-Phrase B1",
    fields=[
        {"name": "German"}, {"name": "English"}, {"name": "Literal"},
        {"name": "Context"}, {"name": "Audio"}, {"name": "Source"},
    ],
    templates=[
        {
            "name": "English → German",
            "qfmt": '<div class="card-type">Phrase · Sag es auf Deutsch</div>\n<div class="english-front">{{English}}</div>',
            "afmt": '{{FrontSide}}\n<hr>\n<div class="german-phrase">{{German}}</div>\n{{Audio}}\n{{#Literal}}<div class="literal">wörtlich: {{Literal}}</div>{{/Literal}}\n{{#Context}}<div class="context">{{Context}}</div>{{/Context}}\n{{#Source}}<div class="source">{{Source}}</div>{{/Source}}',
        },
        {
            "name": "Listening",
            "qfmt": '{{#Audio}}\n<div class="card-type">Phrase · Hören</div>\n{{Audio}}\n<div class="hint">Was hörst du? Was bedeutet es?</div>\n{{/Audio}}',
            "afmt": '{{FrontSide}}\n<hr>\n<div class="german-phrase">{{German}}</div>\n<div class="english">{{English}}</div>\n{{#Context}}<div class="context">{{Context}}</div>{{/Context}}',
        },
    ],
    css=PHRASE_CSS,
)

VERB_MODEL = genanki.Model(
    stable_id("LG-VerbForm-B1-v1"),
    "LG-VerbForm B1",
    fields=[
        {"name": "Infinitive"}, {"name": "English"}, {"name": "Prompt"},
        {"name": "Forms"}, {"name": "Example_DE"}, {"name": "Example_EN"},
        {"name": "Group"}, {"name": "Note"}, {"name": "Audio"},
    ],
    templates=[
        {
            "name": "Formen",
            "qfmt": '<div class="group">{{Group}}</div>\n<div class="infinitive">{{Infinitive}}</div>\n<div class="english">{{English}}</div>\n<div class="prompt">{{Prompt}}</div>',
            "afmt": '{{FrontSide}}\n<hr>\n<div class="forms">{{Forms}}</div>\n<div class="example">\n  <div class="example-de">{{Example_DE}}</div>\n  <div class="example-en">{{Example_EN}}</div>\n</div>\n{{Audio}}\n{{#Note}}<div class="note">{{Note}}</div>{{/Note}}',
        }
    ],
    css=VERB_CSS,
)

CLOZE_MODEL = genanki.Model(
    stable_id("LG-Cloze-B1-v1"),
    "LG-Cloze B1",
    model_type=genanki.Model.CLOZE,
    fields=[
        {"name": "Text"}, {"name": "Translation"}, {"name": "Audio"}, {"name": "Note"},
    ],
    templates=[
        {
            "name": "Cloze",
            "qfmt": '{{cloze:Text}}\n<div class="translation">{{Translation}}</div>',
            "afmt": '{{cloze:Text}}\n<hr>\n{{Audio}}\n<div class="translation">{{Translation}}</div>\n{{#Note}}<div class="note">{{Note}}</div>{{/Note}}',
        }
    ],
    css=CLOZE_CSS,
)


def add_media(prefix: str, key: str, seen_media: set, media_files: list) -> str:
    fname = audio_filename(prefix, key)
    fpath = os.path.join(AUDIO_DIR, fname)
    if os.path.exists(fpath) and os.path.getsize(fpath) > 500:
        if fpath not in seen_media:
            media_files.append(fpath)
            seen_media.add(fpath)
        return f"[sound:{fname}]"
    return ""


def main():
    all_chapters = {}
    all_chapters.update(CHAPTERS_1_4)
    all_chapters.update(CHAPTERS_5_8)
    all_chapters.update(CHAPTERS_9_12)

    decks = []
    media_files = []
    seen_media = set()
    total_notes = 0

    for ch_num, ch in sorted(all_chapters.items()):
        v_deck_name = f"German B1 Vocab::Kapitel {ch_num} - Vocabulary"
        v_deck = genanki.Deck(stable_id(v_deck_name), v_deck_name)
        tag_list = ch["tag"].split()

        for item in ch["vocab"]:
            german, english, pos, conj, ex1_de, ex1_en, ex2_de, ex2_en, ipa, pron_tip = item
            audio_field = add_media("b1_vocab", german, seen_media, media_files)
            v_deck.add_note(genanki.Note(
                model=VOCAB_MODEL,
                fields=[german, english, pos, conj, ex1_de, ex1_en, ex2_de, ex2_en,
                        audio_field, ipa, pron_tip, ch["title"]],
                tags=tag_list,
            ))
            total_notes += 1
        decks.append(v_deck)

        g_deck_name = f"German B1 Vocab::Kapitel {ch_num} - Grammar"
        g_deck = genanki.Deck(stable_id(g_deck_name), g_deck_name)
        for g in ch["grammar"]:
            g_ch, q, rule, e1d, e1e, e2d, e2e, notes = g
            g_deck.add_note(genanki.Note(
                model=GRAMMAR_MODEL,
                fields=[g_ch, q, rule, e1d, e1e, e2d, e2e, notes],
                tags=tag_list,
            ))
            total_notes += 1
        decks.append(g_deck)

    p_deck = genanki.Deck(stable_id("German B1 Vocab::Phrases"), "German B1 Vocab::Phrases")
    for item in PHRASES:
        german, english, literal, context, source, tag = item
        audio_field = add_media("b1_phrase", german, seen_media, media_files)
        p_deck.add_note(genanki.Note(
            model=PHRASE_MODEL,
            fields=[german, english, literal, context, audio_field, source],
            tags=tag.split(),
        ))
        total_notes += 1
    decks.append(p_deck)

    vf_deck = genanki.Deck(stable_id("German B1 Vocab::Verbformen"), "German B1 Vocab::Verbformen")
    for item in VERB_FORMS:
        inf, eng, prompt, forms, ex_de, ex_en, grp, note_txt = item
        audio_field = add_media("b1_verb", ex_de, seen_media, media_files)
        vf_deck.add_note(genanki.Note(
            model=VERB_MODEL,
            fields=[inf, eng, prompt, forms, ex_de, ex_en, grp, note_txt, audio_field],
            tags=["Netzwerk_B1", "verbform"],
        ))
        total_notes += 1
    decks.append(vf_deck)

    cl_deck = genanki.Deck(stable_id("German B1 Vocab::Sentences & Cloze"), "German B1 Vocab::Sentences & Cloze")
    for item in CLOZE_SENTENCES:
        cloze_txt, full_de, trans, note_txt, tag = item
        audio_field = add_media("b1_cloze", full_de, seen_media, media_files)
        cl_deck.add_note(genanki.Note(
            model=CLOZE_MODEL,
            fields=[cloze_txt, trans, audio_field, note_txt],
            tags=tag.split(),
        ))
        total_notes += 1
    decks.append(cl_deck)

    pkg = genanki.Package(decks)
    pkg.media_files = media_files
    pkg.write_to_file(OUT_PATH)
    print(f"Wrote {OUT_PATH} with {len(decks)} subdecks, {total_notes} notes, {len(media_files)} audio files.")


if __name__ == "__main__":
    main()
