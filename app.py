import re
from pathlib import Path

from flask import Flask, render_template, request

from faq_reader import read_faq

BASE_DIR = Path(__file__).resolve().parent
FAQ_SECTIONS = read_faq(BASE_DIR / "data" / "faq.md")

STOP_WORDS = {
    "a", "an", "and", "are", "at", "be", "can", "college", "do", "does",
    "for", "from", "how", "i", "in", "is", "it", "me", "my", "of", "on",
    "or", "please", "the", "this", "to", "what", "when", "where", "which",
    "who", "why", "will", "with", "you", "your",
}

UNKNOWN_ANSWER = (
    "Sorry, I could not find that in the college FAQ. "
    "Please contact the college office for help."
)

app = Flask(__name__)


def words(text):
    """Lowercase words from text, without stop words or simple plurals."""
    result = set()
    for word in re.findall(r"[a-z]+", text.lower()):
        if len(word) <= 2 or word in STOP_WORDS:
            continue
        if len(word) > 3 and word.endswith("s"):
            word = word[:-1]
        result.add(word)
    return result


def find_answer(question):
    """Return the best matching FAQ section, or None if nothing matches."""
    query_words = words(question)
    if not query_words:
        return None

    best_section = None
    best_score = 0

    for section in FAQ_SECTIONS:
        title_words = words(section["title"])
        text_words = words(section["text"])
        score = 4 * len(query_words & title_words) + len(query_words & text_words)
        if score > best_score:
            best_score = score
            best_section = section

    return best_section


@app.route("/", methods=["GET", "POST"])
def home():
    question = ""
    result = None

    if request.method == "POST":
        question = request.form.get("question", "").strip()

        if question:
            section = find_answer(question)
            if section:
                result = {
                    "answer": section["text"],
                    "mode": "faq",
                    "source": section["title"],
                }
            else:
                result = {
                    "answer": UNKNOWN_ANSWER,
                    "mode": "unknown",
                    "source": None,
                }

    return render_template(
        "index.html",
        question=question,
        result=result,
    )


if __name__ == "__main__":
    app.run(debug=True)
