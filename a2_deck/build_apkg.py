"""Build German_A2_Vocab.apkg matching the structure and styling of German_A1_Vocab.apkg."""
import hashlib
import os
import genanki

from data_kap1_4 import CHAPTERS_1_4
from data_kap5_8 import CHAPTERS_5_8
from data_kap9_12 import CHAPTERS_9_12
from data_phrases_verbs import PHRASES, VERB_FORMS
from data_cloze import CLOZE_SENTENCES
from generate_audio import audio_filename, AUDIO_DIR

OUT_PATH = os.path.join(os.path.dirname(__file__), "..", "German_A2_Vocab.apkg")


def stable_id(seed: str) -> int:
    """Generate a deterministic positive 31-bit integer ID from a seed string."""
    return int(hashlib.md5(seed.encode("utf-8")).hexdigest()[:8], 16) & 0x7FFFFFFF


VOCAB_CSS = """.card {
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Arial, sans-serif;
  font-size: 20px;
  text-align: center;
  color: #1f2328;
  padding: 24px 20px;
  line-height: 1.45;
}
.nightMode .card, .night_mode .card, .card.nightMode, .card.night_mode {
  color: #f0f3f6;
}
.german-word {
  font-size: 30px;
  font-weight: 700;
  color: #111827;
  margin-bottom: 8px;
}
.nightMode .german-word, .night_mode .german-word { color: #f8fafc; }
.german-word.feminine  { color: #c0392b; }
.german-word.masculine { color: #1d6fd6; }
.german-word.neuter    { color: #1e8449; }
.nightMode .german-word.feminine,  .night_mode .german-word.feminine  { color: #ff7b72; }
.nightMode .german-word.masculine, .night_mode .german-word.masculine { color: #6cb6ff; }
.nightMode .german-word.neuter,    .night_mode .german-word.neuter    { color: #56d364; }
.english-word {
  font-size: 26px;
  font-weight: 600;
  color: #1f2328;
  margin-bottom: 8px;
}
.nightMode .english-word, .night_mode .english-word { color: #f0f3f6; }
.english {
  font-size: 24px;
  color: #1e6b45;
  font-weight: 700;
  margin: 10px 0;
}
.nightMode .english, .night_mode .english { color: #7ee787; }
.pos {
  font-size: 14px;
  color: #6b7280;
  font-style: italic;
  margin-bottom: 4px;
}
.nightMode .pos, .night_mode .pos { color: #9ca3af; }
.conj {
  font-size: 15px;
  color: #4b5563;
  margin-bottom: 10px;
}
.nightMode .conj, .night_mode .conj { color: #cbd5e1; }
.ipa {
  font-size: 15px;
  color: #6b7280;
  font-family: 'Lucida Sans Unicode', 'DejaVu Sans', sans-serif;
  margin-bottom: 6px;
}
.nightMode .ipa, .night_mode .ipa { color: #9ca3af; }
.example {
  background: #f6f8fa;
  border-left: 3px solid #4a90d9;
  padding: 10px 15px;
  margin: 12px auto;
  max-width: 520px;
  text-align: left;
  border-radius: 6px;
}
.nightMode .example, .night_mode .example {
  background: #36393f;
  border-left-color: #6cb6ff;
}
.example-de { font-style: italic; color: #111827; margin-bottom: 4px; }
.nightMode .example-de, .night_mode .example-de { color: #f8fafc; }
.example-en { color: #57606a; font-size: 16px; }
.nightMode .example-en, .night_mode .example-en { color: #b6bec9; }
.pron-tip {
  background: #fff8e1;
  border: 1px solid #f5c542;
  border-radius: 6px;
  padding: 8px 12px;
  font-size: 15px;
  color: #7c5800;
  margin: 10px auto 0;
  max-width: 520px;
}
.nightMode .pron-tip, .night_mode .pron-tip {
  background: #3a3322;
  border-color: #d29922;
  color: #f2cc60;
}
.chapter { font-size: 13px; color: #6b7280; margin-bottom: 8px; }
.nightMode .chapter, .night_mode .chapter { color: #9ca3af; }
hr { border: none; border-top: 1px solid #d0d7de; margin: 16px auto; max-width: 520px; }
.nightMode hr, .night_mode hr { border-top-color: #4b5563; }
"""

GENDER_SCRIPT = """<script>
(function(){
  var el=document.querySelector(".german-word");
  if(!el) return;
  var t=el.textContent.trim();
  if(t.startsWith("die "))el.classList.add("feminine");
  else if(t.startsWith("der "))el.classList.add("masculine");
  else if(t.startsWith("das "))el.classList.add("neuter");
})();
</script>"""

VOCAB_MODEL = genanki.Model(
    stable_id("LG-Vocab-A2-v1"),
    "LG-Vocab A2",
    fields=[
        {"name": "German"},
        {"name": "English"},
        {"name": "Part_of_Speech"},
        {"name": "Conjugation_Forms"},
        {"name": "Example_DE"},
        {"name": "Example_EN"},
        {"name": "Example2_DE"},
        {"name": "Example2_EN"},
        {"name": "Example3_DE"},
        {"name": "Example3_EN"},
        {"name": "Audio"},
        {"name": "IPA"},
        {"name": "Pronunciation_Tip"},
        {"name": "Chapter"},
        {"name": "Image"},
    ],
    templates=[
        {
            "name": "German → English",
            "qfmt": '<div class="chapter">{{Chapter}}</div>\n<div class="german-word">{{German}}</div>\n{{#IPA}}<div class="ipa">[{{IPA}}]</div>{{/IPA}}\n{{Audio}}\n' + GENDER_SCRIPT,
            "afmt": '{{FrontSide}}\n<hr>\n{{#Image}}<div class="image">{{Image}}</div>{{/Image}}\n<div class="english">{{English}}</div>\n<div class="pos">{{Part_of_Speech}}</div>\n{{#Conjugation_Forms}}<div class="conj">{{Conjugation_Forms}}</div>{{/Conjugation_Forms}}\n<div class="example">\n  <div class="example-de">{{Example_DE}}</div>\n  <div class="example-en">{{Example_EN}}</div>\n</div>\n{{#Example2_DE}}\n<div class="example">\n  <div class="example-de">{{Example2_DE}}</div>\n  <div class="example-en">{{Example2_EN}}</div>\n</div>\n{{/Example2_DE}}\n{{#Pronunciation_Tip}}<div class="pron-tip">{{Pronunciation_Tip}}</div>{{/Pronunciation_Tip}}',
        },
        {
            "name": "English → German",
            "qfmt": '<div class="chapter">{{Chapter}}</div>\n<div class="english-word">{{English}}</div>\n<div class="pos">{{Part_of_Speech}}</div>',
            "afmt": '{{FrontSide}}\n<hr>\n<div class="german-word">{{German}}</div>\n{{#IPA}}<div class="ipa">[{{IPA}}]</div>{{/IPA}}\n{{Audio}}\n{{#Conjugation_Forms}}<div class="conj">{{Conjugation_Forms}}</div>{{/Conjugation_Forms}}\n<div class="example">\n  <div class="example-de">{{Example_DE}}</div>\n  <div class="example-en">{{Example_EN}}</div>\n</div>\n{{#Example2_DE}}\n<div class="example">\n  <div class="example-de">{{Example2_DE}}</div>\n  <div class="example-en">{{Example2_EN}}</div>\n</div>\n{{/Example2_DE}}\n{{#Pronunciation_Tip}}<div class="pron-tip">{{Pronunciation_Tip}}</div>{{/Pronunciation_Tip}}\n' + GENDER_SCRIPT,
        },
    ],
    css=VOCAB_CSS,
)

GRAMMAR_CSS = """.card {
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Arial, sans-serif;
  font-size: 20px;
  text-align: center;
  color: #1f2328;
  padding: 24px 20px;
  line-height: 1.45;
}
.nightMode .card, .night_mode .card, .card.nightMode, .card.night_mode {
  color: #f0f3f6;
}
.grammar-question {
  font-size: 24px;
  font-weight: 700;
  color: #111827;
  margin: 10px auto;
  max-width: 560px;
}
.nightMode .grammar-question, .night_mode .grammar-question { color: #f8fafc; }
.rule {
  font-size: 19px;
  font-weight: 600;
  color: #c0392b;
  margin: 12px auto;
  max-width: 560px;
  white-space: pre-line;
}
.nightMode .rule, .night_mode .rule { color: #ff8b7b; }
.example {
  background: #f6f8fa;
  border-left: 3px solid #e74c3c;
  padding: 10px 15px;
  margin: 12px auto;
  max-width: 520px;
  text-align: left;
  border-radius: 6px;
}
.nightMode .example, .night_mode .example {
  background: #36393f;
  border-left-color: #ff7b72;
}
.example-de { font-style: italic; color: #111827; margin-bottom: 4px; }
.nightMode .example-de, .night_mode .example-de { color: #f8fafc; }
.example-en { color: #57606a; font-size: 16px; }
.nightMode .example-en, .night_mode .example-en { color: #b6bec9; }
.notes {
  font-size: 15px;
  color: #4b5563;
  margin: 12px auto 0;
  max-width: 520px;
  font-style: italic;
  background: #eef2f6;
  padding: 10px 12px;
  border-radius: 6px;
}
.nightMode .notes, .night_mode .notes {
  background: #3a3322;
  color: #f2cc60;
}
.chapter { font-size: 13px; color: #6b7280; margin-bottom: 8px; }
.nightMode .chapter, .night_mode .chapter { color: #9ca3af; }
hr { border: none; border-top: 1px solid #d0d7de; margin: 16px auto; max-width: 520px; }
.nightMode hr, .night_mode hr { border-top-color: #4b5563; }
"""

GRAMMAR_MODEL = genanki.Model(
    stable_id("LG-Grammar-A2-v1"),
    "LG-Grammar A2",
    fields=[
        {"name": "Chapter"},
        {"name": "Question"},
        {"name": "Rule"},
        {"name": "Example1_DE"},
        {"name": "Example1_EN"},
        {"name": "Example2_DE"},
        {"name": "Example2_EN"},
        {"name": "Notes"},
        {"name": "Image"},
    ],
    templates=[
        {
            "name": "Grammar Card",
            "qfmt": '<div class="chapter">{{Chapter}}</div>\n<div class="grammar-question">{{Question}}</div>',
            "afmt": '{{FrontSide}}\n<hr>\n<div class="rule">{{Rule}}</div>\n{{#Image}}<div class="grammar-image">{{Image}}</div>{{/Image}}\n<div class="example">\n  <div class="example-de">{{Example1_DE}}</div>\n  <div class="example-en">{{Example1_EN}}</div>\n</div>\n{{#Example2_DE}}<div class="example">\n  <div class="example-de">{{Example2_DE}}</div>\n  <div class="example-en">{{Example2_EN}}</div>\n</div>{{/Example2_DE}}\n{{#Notes}}<div class="notes">{{Notes}}</div>{{/Notes}}',
        }
    ],
    css=GRAMMAR_CSS,
)

PHRASE_CSS = """.card {
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Arial, sans-serif;
  font-size: 20px;
  text-align: center;
  color: #1f2328;
  padding: 24px 20px;
  line-height: 1.45;
}
.nightMode .card, .night_mode .card, .card.nightMode, .card.night_mode {
  color: #f0f3f6;
}
.card-type {
  font-size: 12px;
  color: #6b7280;
  margin-bottom: 8px;
  letter-spacing: 0.5px;
  text-transform: uppercase;
}
.nightMode .card-type, .night_mode .card-type { color: #9ca3af; }
.english-front {
  font-size: 24px;
  color: #1e6b45;
  font-weight: 700;
  margin: 10px 0;
}
.nightMode .english-front, .night_mode .english-front { color: #7ee787; }
.german-phrase {
  font-size: 26px;
  font-weight: 700;
  color: #111827;
  margin: 10px 0;
}
.nightMode .german-phrase, .night_mode .german-phrase { color: #f8fafc; }
.english {
  font-size: 22px;
  color: #1e6b45;
  font-weight: 700;
  margin: 10px 0;
}
.nightMode .english, .night_mode .english { color: #7ee787; }
.literal {
  font-size: 15px;
  font-style: italic;
  color: #6b7280;
  margin: 6px 0;
}
.nightMode .literal, .night_mode .literal { color: #9ca3af; }
.context {
  background: #f6f8fa;
  border-left: 3px solid #4a90d9;
  padding: 10px 15px;
  margin: 12px auto;
  text-align: left;
  border-radius: 6px;
  font-size: 16px;
  color: #374151;
  max-width: 480px;
}
.nightMode .context, .night_mode .context {
  background: #36393f;
  border-left-color: #6cb6ff;
  color: #d1d5db;
}
.hint {
  font-size: 15px;
  color: #6b7280;
  font-style: italic;
  margin-top: 8px;
}
.nightMode .hint, .night_mode .hint { color: #9ca3af; }
.source { font-size: 12px; color: #6b7280; margin-top: 10px; }
.nightMode .source, .night_mode .source { color: #9ca3af; }
hr { border: none; border-top: 1px solid #d0d7de; margin: 16px auto; max-width: 520px; }
.nightMode hr, .night_mode hr { border-top-color: #4b5563; }
"""

PHRASE_MODEL = genanki.Model(
    stable_id("LG-Phrase-A2-v1"),
    "LG-Phrase A2",
    fields=[
        {"name": "German"},
        {"name": "English"},
        {"name": "Literal"},
        {"name": "Context"},
        {"name": "Audio"},
        {"name": "Source"},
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

VERB_CSS = """.card {
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Arial, sans-serif;
  font-size: 20px;
  text-align: center;
  color: #1f2328;
  padding: 24px 20px;
  line-height: 1.45;
}
.nightMode .card, .night_mode .card, .card.nightMode, .card.night_mode {
  color: #f0f3f6;
}
.group { font-size: 12px; color: #fff; background: #5b7fa6; border-radius: 4px;
  padding: 3px 10px; display: inline-block; margin-bottom: 8px; }
.infinitive { font-size: 28px; font-weight: 700; color: #111827; }
.nightMode .infinitive, .night_mode .infinitive { color: #f8fafc; }
.english { font-size: 16px; color: #6b7280; margin: 4px 0 10px; }
.nightMode .english, .night_mode .english { color: #9ca3af; }
.prompt { font-size: 22px; color: #1e6b45; margin-top: 10px; font-weight: 600; }
.nightMode .prompt, .night_mode .prompt { color: #7ee787; }
.forms { font-size: 24px; font-weight: 700; color: #c0392b; margin: 10px 0; }
.nightMode .forms, .night_mode .forms { color: #ff8b7b; }
.example { background: #f6f8fa; border-left: 3px solid #4a90d9; padding: 10px 15px;
  margin: 12px auto; text-align: left; border-radius: 6px; max-width: 480px; }
.nightMode .example, .night_mode .example {
  background: #36393f;
  border-left-color: #6cb6ff;
}
.example-de { font-style: italic; color: #111827; }
.nightMode .example-de, .night_mode .example-de { color: #f8fafc; }
.example-en { color: #57606a; font-size: 16px; }
.nightMode .example-en, .night_mode .example-en { color: #b6bec9; }
.note { background: #fff8e1; border: 1px solid #f5c542; border-radius: 6px;
  padding: 8px 12px; font-size: 15px; color: #7c5800; margin: 10px auto 0; max-width: 480px; }
.nightMode .note, .night_mode .note {
  background: #3a3322;
  border-color: #d29922;
  color: #f2cc60;
}
hr { border: none; border-top: 1px solid #d0d7de; margin: 16px auto; max-width: 480px; }
.nightMode hr, .night_mode hr { border-top-color: #4b5563; }
"""

VERB_MODEL = genanki.Model(
    stable_id("LG-VerbForm-A2-v2"),
    "LG-VerbForm A2",
    fields=[
        {"name": "Infinitive"},
        {"name": "English"},
        {"name": "Prompt"},
        {"name": "Forms"},
        {"name": "Example_DE"},
        {"name": "Example_EN"},
        {"name": "Group"},
        {"name": "Note"},
        {"name": "Audio"},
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

CLOZE_CSS = """.card {
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Arial, sans-serif;
  font-size: 22px;
  text-align: center;
  color: #1f2328;
  padding: 24px 20px;
  line-height: 1.5;
}
.nightMode .card, .night_mode .card, .card.nightMode, .card.night_mode {
  color: #f0f3f6;
}
.cloze { font-weight: 700; color: #d9480f; }
.nightMode .cloze, .night_mode .cloze { color: #ff9e64; }
.translation { font-size: 18px; color: #1e6b45; margin: 12px 0; }
.nightMode .translation, .night_mode .translation { color: #7ee787; }
.note {
  background: #f6f8fa;
  border-left: 3px solid #4a90d9;
  padding: 8px 12px;
  font-size: 15px;
  color: #4b5563;
  margin: 12px auto;
  max-width: 480px;
  text-align: left;
  border-radius: 6px;
}
.nightMode .note, .night_mode .note {
  background: #36393f;
  border-left-color: #6cb6ff;
  color: #cbd5e1;
}
hr { border: none; border-top: 1px solid #d0d7de; margin: 16px auto; max-width: 480px; }
.nightMode hr, .night_mode hr { border-top-color: #4b5563; }
"""

CLOZE_MODEL = genanki.Model(
    stable_id("LG-Cloze-A2-v1"),
    "LG-Cloze A2",
    model_type=genanki.Model.CLOZE,
    fields=[
        {"name": "Text"},
        {"name": "Translation"},
        {"name": "Audio"},
        {"name": "Note"},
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
        v_deck_name = f"German A2 Vocab::Kapitel {ch_num} - Vocabulary"
        v_deck = genanki.Deck(stable_id(v_deck_name), v_deck_name)
        tag_list = ch["tag"].split()

        for item in ch["vocab"]:
            german, english, pos, conj, ex1_de, ex1_en, ex2_de, ex2_en, ipa, pron_tip = item
            fname = audio_filename("a2_vocab", german)
            fpath = os.path.join(AUDIO_DIR, fname)
            audio_field = ""
            if os.path.exists(fpath) and os.path.getsize(fpath) > 500:
                audio_field = f"[sound:{fname}]"
                if fpath not in seen_media:
                    media_files.append(fpath)
                    seen_media.add(fpath)

            note = genanki.Note(
                model=VOCAB_MODEL,
                fields=[
                    german, english, pos, conj,
                    ex1_de, ex1_en, ex2_de, ex2_en, "", "",
                    audio_field, ipa, pron_tip, ch["title"], ""
                ],
                tags=tag_list,
            )
            v_deck.add_note(note)
            total_notes += 1

        decks.append(v_deck)

        g_deck_name = f"German A2 Vocab::Kapitel {ch_num} - Grammar"
        g_deck = genanki.Deck(stable_id(g_deck_name), g_deck_name)
        for g in ch["grammar"]:
            g_ch, q, rule, e1d, e1e, e2d, e2e, notes = g
            note = genanki.Note(
                model=GRAMMAR_MODEL,
                fields=[g_ch, q, rule, e1d, e1e, e2d, e2e, notes, ""],
                tags=tag_list,
            )
            g_deck.add_note(note)
            total_notes += 1
        decks.append(g_deck)

    p_deck_name = "German A2 Vocab::Phrases"
    p_deck = genanki.Deck(stable_id(p_deck_name), p_deck_name)
    for item in PHRASES:
        german, english, literal, context, source, tag = item
        fname = audio_filename("a2_phrase", german)
        fpath = os.path.join(AUDIO_DIR, fname)
        audio_field = ""
        if os.path.exists(fpath) and os.path.getsize(fpath) > 500:
            audio_field = f"[sound:{fname}]"
            if fpath not in seen_media:
                media_files.append(fpath)
                seen_media.add(fpath)

        note = genanki.Note(
            model=PHRASE_MODEL,
            fields=[german, english, literal, context, audio_field, source],
            tags=tag.split(),
        )
        p_deck.add_note(note)
        total_notes += 1
    decks.append(p_deck)

    vf_deck_name = "German A2 Vocab::Verbformen"
    vf_deck = genanki.Deck(stable_id(vf_deck_name), vf_deck_name)
    for item in VERB_FORMS:
        inf, eng, prompt, forms, ex_de, ex_en, grp, note_txt = item
        fname = audio_filename("a2_verb", ex_de)
        fpath = os.path.join(AUDIO_DIR, fname)
        audio_field = ""
        if os.path.exists(fpath) and os.path.getsize(fpath) > 500:
            audio_field = f"[sound:{fname}]"
            if fpath not in seen_media:
                media_files.append(fpath)
                seen_media.add(fpath)
        note = genanki.Note(
            model=VERB_MODEL,
            fields=[inf, eng, prompt, forms, ex_de, ex_en, grp, note_txt, audio_field],
            tags=["Netzwerk_A2", "verbform"],
        )
        vf_deck.add_note(note)
        total_notes += 1
    decks.append(vf_deck)

    cl_deck_name = "German A2 Vocab::Sentences & Cloze"
    cl_deck = genanki.Deck(stable_id(cl_deck_name), cl_deck_name)
    for item in CLOZE_SENTENCES:
        cloze_txt, full_de, trans, note_txt, tag = item
        fname = audio_filename("a2_cloze", full_de)
        fpath = os.path.join(AUDIO_DIR, fname)
        audio_field = ""
        if os.path.exists(fpath) and os.path.getsize(fpath) > 500:
            audio_field = f"[sound:{fname}]"
            if fpath not in seen_media:
                media_files.append(fpath)
                seen_media.add(fpath)
        note = genanki.Note(
            model=CLOZE_MODEL,
            fields=[cloze_txt, trans, audio_field, note_txt],
            tags=tag.split(),
        )
        cl_deck.add_note(note)
        total_notes += 1
    decks.append(cl_deck)

    pkg = genanki.Package(decks)
    pkg.media_files = media_files
    pkg.write_to_file(OUT_PATH)
    print(f"Wrote {OUT_PATH} with {len(decks)} subdecks, {total_notes} notes, {len(media_files)} audio files.")


if __name__ == "__main__":
    main()
