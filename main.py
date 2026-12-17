import os
from flask import Flask, abort, render_template, request
from helpers.verbs import verb
from helpers.conjugation import VerbFormError, causative, conjugate, number_componsate, numbers_to_letters, passive
from helpers.groups import group as get_group
from helpers.latin_to_arabic import arabic_consonants_to_latin, lattoar

app = Flask(__name__)


@app.template_filter("arabic")
def arabic_script(text, alif_maqsura=False):
    return lattoar(text, alif_maqsura)


def get_public(verb, override):
#just to anchor irregular verbs to exixting verb groups
    match verb:
        case "raa" | "bee":
            return "CCVV"
        case "jee":
            return "CVVC"
        case _: return get_group(verb, override)


WIKI_PAGES = {
    "groups": {
        "title": "Verb groups",
        "summary": "A group tells the conjugator which stem-building pattern to use. It describes the verb's shape, not its meaning.",
        "sections": [
            {
                "heading": "Reading C and V patterns",
                "paragraphs": [
                    "C stands for a consonant and V for a vowel. A label such as CCVC records the order of those sounds in a pattern.",
                    "For example, kteb is classified as CCVC: consonant, consonant, vowel, consonant. The conjugator uses that shape to choose how it builds the verb's stems.",
                ],
            },
            {
                "heading": "Other group labels",
                "paragraphs": [
                    "Some longer verbs are grouped by their ending shape instead: V1 ends in CV, V2 in CVC, and V3 in VVC. CCCVV is handled as a special pattern.",
                    "A leading t-/te- may be classified as a passive pattern (P), while st-/sta- may be classified as an estimative pattern (E). For example, PCCVC means a passive-prefixed form whose underlying pattern is CCVC.",
                ],
            },
            {
                "heading": "What groups do not tell you",
                "paragraphs": [
                    "A group is an instruction for the conjugation rules; it is not a tense or a definition of the verb. A small set of irregular verbs uses stored paradigms instead of the regular group rules.",
                ],
            },
        ],
        "related": [("Weakness", "weakness"), ("Override", "override")],
    },
    "override": {
        "title": "Override prefix check",
        "summary": "This option controls whether the classifier treats certain opening letters as a derived-form prefix.",
        "sections": [
            {
                "heading": "What the check does",
                "paragraphs": [
                    "By default, the classifier checks for t-/te- passive patterns and st-/sta- estimative patterns. When it recognizes one, it classifies the remaining verb pattern and marks the result with P or E.",
                    "Turning on Override skips that automatic prefix check and classifies the whole spelling instead.",
                ],
            },
            {
                "heading": "When to use it",
                "paragraphs": [
                    "Use it when the verb genuinely begins with t- or st- as part of its spelling, rather than with a passive or estimative prefix. It changes classification; it does not make an otherwise unsupported verb pattern valid.",
                ],
            },
        ],
        "related": [("Verb groups", "groups"), ("Weakness", "weakness")],
    },
    "weakness": {
        "title": "Weakness",
        "summary": "This field is used differently by different verb groups. The notes below describe what the current conjugator does.",
        "sections": [
            {
                "heading": "What to enter",
                "paragraphs": [
                    "The value is a rule input, not a general rating of how irregular or difficult a verb is. Check the verb's group first: some groups use the value directly, some derive it from the verb, and one group expects a specific code.",
                ],
            },
            {
                "heading": "How it works in the first four patterns",
                "paragraphs": [
                    "These are the first four four-letter patterns in the conjugator: CVCC, CCVC, CCVV, and CVVC. The field has a different job in each one.",
                    "In this spelling system, schwa is written e, not a. For nsee, weakness e is correct; choosing a generates nansaaw, which is not the right form for this verb.",
                ],
                "items": [
                    {
                        "term": "CVCC",
                        "description": "Inserted directly in place of the verb's vowel when the non-past stems are built. Enter the vowel or sequence you want in those stems.",
                        "examples": [
                            {
                                "verb": "ħatt",
                                "label": "non-past, 1st singular",
                                "forms": [{"before": "nħ", "highlight": "o", "after": "tt", "input": "o"}],
                            },
                            {
                                "verb": "madd",
                                "label": "non-past, 1st singular",
                                "forms": [{"before": "nm", "highlight": "e", "after": "dd", "input": "e"}],
                            },
                        ],
                    },
                    {
                        "term": "CCVC",
                        "description": "If the third character is not a, the conjugator takes the vowel from the verb and ignores this field. If it is a, the field's value is used at the start of the non-past stems; enter the intended weak vowel or sequence for that case.",
                        "examples": [
                            {
                                "verb": "ĝmal",
                                "label": "non-past, 1st singular",
                                "forms": [{"before": "n", "highlight": "a", "after": "ĝmel", "input": "a"}],
                            },
                            {
                                "verb": "dꝁal",
                                "label": "non-past, 1st singular",
                                "forms": [{"before": "n", "highlight": "o", "after": "dꝁel", "input": "o"}],
                            },
                            {
                                "verb": "kteb / ħsol",
                                "label": "non-past, 1st singular; medial e/o is taken from the verb",
                                "forms": [{"form": "nekteb / noħsel", "input": "leave blank"}],
                            },
                        ],
                    },
                    {
                        "term": "CCVV",
                        "description": "Repeated in the generated stems. The exact value a selects an a-pattern; any other value selects an e-pattern. This branch is designed around a single vowel, not the CVVC codes below.",
                        "examples": [
                            {
                                "verb": "qraa",
                                "label": "non-past, 1st singular",
                                "forms": [{"before": "naqr", "highlight": "a", "after": "", "input": "a"}],
                            },
                            {
                                "verb": "mşee",
                                "label": "non-past, 1st singular",
                                "forms": [{"before": "nemş", "highlight": "i", "after": "", "input": "i"}],
                            },
                            {
                                "verb": "nsee",
                                "label": "non-past, 1st singular",
                                "forms": [{"before": "nens", "highlight": "e", "after": "", "input": "e"}],
                            },
                            {
                                "verb": "nsee",
                                "label": "1st-person plural",
                                "forms": [
                                    {"before": "nens", "highlight": "ee", "after": "w", "input": "e"},
                                    {"before": "nans", "highlight": "aa", "after": "w", "input": "a", "status": "second form is not correct for nsee"},
                                ],
                            },
                        ],
                    },
                    {
                        "term": "CVVC",
                        "description": "Must be one of the codes in the table below. The first mapped vowel is used in the past stem, and the second in the non-past stem.",
                    },
                ],
            },
            {
                "heading": "CVVC examples",
                "paragraphs": [
                    "Enter the weakness shown in the first column. Each row shows infinitive → past / non-past.",
                ],
                "cvvc_examples": [
                    {"weakness": "oa", "verb": "ꝁaaf", "past": "ꝁoft", "non_past": "nꝁaaf"},
                    {"weakness": "oi", "verb": "taab", "past": "tobt", "non_past": "ntiib"},
                    {"weakness": "ee", "verb": "beet", "past": "bett", "non_past": "nbeet"},
                    {"weakness": "ou", "verb": "qaal", "past": "qolt", "non_past": "nqoul"},
                    {"weakness": "ei", "verb": "zeed", "past": "zedt", "non_past": "nziid"},
                ],
            },
        ],
        "related": [("Verb groups", "groups"), ("Override", "override")],
    },
}

#def front (K, x): K = [x*2] + K

@app.route("/wiki/<topic>")
def wiki(topic):
    page = WIKI_PAGES.get(topic)
    if page is None:
        abort(404)
    return render_template("wiki.html", html_lang="en", page=page)


@app.route("/examples")
def examples():
    def build_example(details):
        spelling = details["spelling"]
        weakness = details.get("weakness", "")
        result = verb(spelling, weakness)
        return {
            **details,
            "forms": result.L,
            "group": get_public(spelling, False),
        }

    featured = build_example({
        "spelling": "kteb",
        "weakness": "",
    })
    long_vowel_examples = [
        build_example({
            "spelling": "mşee",
            "weakness": "i",
            "prefix": "mş",
            "long_vowel": "ee",
            "short_spelling": "mşe",
            "note": "Keep both vowels in the verb spelling; weakness i corresponds to the final -i in the non-past form.",
        }),
        build_example({
            "spelling": "nsee",
            "weakness": "e",
            "prefix": "ns",
            "long_vowel": "ee",
            "short_spelling": "nse",
            "note": "The long ee belongs in the entered form; weakness e corresponds to the final -e in the non-past form.",
        }),
        build_example({
            "spelling": "qraa",
            "weakness": "a",
            "prefix": "qr",
            "long_vowel": "aa",
            "short_spelling": "qra",
            "note": "Keep the final aa in the verb spelling; weakness a corresponds to the final -a in the non-past form.",
        }),
        build_example({
            "spelling": "jree",
            "weakness": "i",
            "prefix": "jr",
            "long_vowel": "ee",
            "short_spelling": "jre",
            "note": "Keep both vowels; weakness i corresponds to the final -i in the non-past form.",
        }),
    ]
    final_vowel_examples = [
        build_example({"spelling": "ĝadde", "highlight_sequence": "ee"}),
        build_example({"spelling": "ĝadda", "highlight_sequence": "aa"}),
    ]
    parameter_examples = [
        build_example({
            "spelling": "klee",
            "weakness": "",
            "note": "This irregular verb has a stored paradigm, so leave weakness blank.",
        }),
        build_example({
            "spelling": "bnee",
            "weakness": "i",
            "note": "This regular pattern needs weakness i to build its stems.",
        }),
    ]

    return render_template(
        "examples.html",
        html_lang="en",
        featured=featured,
        long_vowel_examples=long_vowel_examples,
        final_vowel_examples=final_vowel_examples,
        parameter_examples=parameter_examples,
        number_spellings=number_componsate.items(),
    )


@app.route("/", methods=["GET", "POST"])
def home():
    error = None
    group = None
    L = []
    override = False
    form_action = "active"
    show_passive = False
    show_causative = False
    passive_L = None
    passive_group = None
    causative_L = None
    causative_group = None
    can_causative = False
    show_arabic = True
    alif_maqsura = False

    if request.method == "POST":
        raw_verb_input = request.form.get("verb_input", "").strip().lower()
        verb_input = arabic_consonants_to_latin(numbers_to_letters(raw_verb_input))
        weakness = request.form.get("weakness", "").strip().lower()
        override = request.form.get("override") == "1"
        if "show_arabic" in request.form:
            show_arabic = "1" in request.form.getlist("show_arabic")
        alif_maqsura = request.form.get("alif_maqsura") == "1"
        form_action = request.form.get("form_action", "active")
        show_passive = request.form.get("show_passive") == "1"
        show_causative = request.form.get("show_causative") == "1"
        if verb_input:
            try:
                result = verb(verb_input, weakness, override)
                group = get_public(verb_input, override)
                L = result.L
                try:
                    causative_verb = causative(verb_input, weakness, override)
                    causative_L = conjugate(causative_verb, weakness, override)
                    causative_group = get_public(causative_verb, override)
                    can_causative = True
                except (ValueError, KeyError, IndexError, VerbFormError):
                    causative_L = None
                    causative_group = None

                if form_action == "toggle_passive":
                    show_passive = not show_passive
                elif form_action == "toggle_causative":
                    if can_causative:
                        show_causative = not show_causative
                    else:
                        error = "This verb does not have a causative form."
                elif form_action != "active":
                    error = "Please choose a valid verb form."

                if not can_causative:
                    show_causative = False
                if show_passive:
                    passive_verb = passive(verb_input)
                    passive_L = conjugate(passive_verb, weakness, override)
                    passive_group = get_public(passive_verb, override)
                #a, b, c = L
                #front(a, "Past")
                #front(b, "Non-past")
                #front(c, "Imperative")
                #L = [a, b, c]
            except (ValueError, KeyError, IndexError, VerbFormError):
                error = "Please enter a valid verb or valid weakness."
        else:
            error = "Please enter a verb."

    return render_template(
        "index.html",
        html_lang="en",
        group=group,
        L=L,
        error=error,
        override=override,
        show_arabic=show_arabic,
        alif_maqsura=alif_maqsura,
        show_passive=show_passive,
        show_causative=show_causative,
        passive_L=passive_L,
        passive_group=passive_group,
        causative_L=causative_L if show_causative else None,
        causative_group=causative_group,
        can_causative=can_causative,
    )


if __name__ == "__main__":
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1")