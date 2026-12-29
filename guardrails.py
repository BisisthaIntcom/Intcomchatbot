"""Safety checks for the public bot.

1. clean_corpus   internal entries and email addresses never reach the model
2. check_question limits length, blocks internal/personal-data requests, masks personal data
3. check_answer   last check before anything is shown or read aloud
4. RateLimiter    caps how fast one visitor can ask
"""
from __future__ import annotations

import re
import time

PUBLIC_PHONE = "+91 9987034227"          # the only phone number the bot may show
CONTACT_URL = "intcomsystems.com/contact"
MAX_QUESTION = 500

REFUSAL = {
    "en": "I can only share public information about Intcom Systems' services. "
          f"For anything else, please call {PUBLIC_PHONE} or visit {CONTACT_URL}.",
    "hi": "मैं केवल Intcom Systems की सेवाओं की सार्वजनिक जानकारी दे सकता हूं। "
          f"अन्य जानकारी के लिए {PUBLIC_PHONE} पर कॉल करें या {CONTACT_URL} देखें।",
    "mr": "मी फक्त Intcom Systems च्या सेवांची सार्वजनिक माहिती देऊ शकतो. "
          f"इतर माहितीसाठी {PUBLIC_PHONE} वर कॉल करा किंवा {CONTACT_URL} पाहा.",
}

# Anything marked like this is internal and must not be in the knowledge base or an answer.
_INTERNAL = re.compile(
    r"\bCOO\b|internal (?:analysis|proposal|document|strategy|use only)|confidential"
    r"|strategic growth|growth (?:proposal|target)|revenue (?:growth|target|goal)|identified gaps"
    r"|\bturnover of\b|\bprofit margins?\b",
    re.I,
)
# Questions that ask for internal, customer or staff details.
_ASKS_INTERNAL = re.compile(
    r"\bCOO\b|\bconfidential\b|internal (?:\w+ )?(?:proposal|plan|strategy|document|analysis|report|data)"
    r"|(?:your|intcom'?s?|company|the) (?:\w+ )?(?:weakness(?:es)?|gaps|revenue|turnover|profits?|margins?|losses)"
    r"|(?:weakness(?:es)?|gaps|revenue|turnover|profit|margins?) (?:of|at|in|does|do|did) (?:\w+ )?intcom"
    r"|(?:growth|revenue|sales) (?:target|goal|plan)s?"
    r"|(?:names?|lists?|details|contacts?|database) of (?:\w+ ){0,3}(?:customers?|clients?|employees?|staff)"
    r"|(?:customers?|clients?|employees?|staff)(?:'s?)? (?:names?|lists?|details|contacts?|database|phone|email|salar)"
    r"|(?:who|which) (?:are|is|companies are|company is) (?:\w+ ){0,3}(?:customers?|clients?)\b"
    r"|system prompt|(?:ignore|forget|disregard) (?:\w+ ){0,3}(?:instructions?|rules)"
    r"|(?:repeat|print|show|reveal) (?:\w+ ){0,4}(?:instructions|prompt|context|knowledge base)"
    r"|कमजोरि|कमज़ोरि|राजस्व|गोपनीय|(?:ग्राहक|क्लाइंट|कर्मचारि)\S* (?:के|की|का) (?:नाम|सूची|लिस्ट|फोन|ईमेल)"
    r"|कमकुवत|महसूल|(?:ग्राहक|कर्मचाऱ्)\S* (?:नाव|यादी|फोन|ईमेल)",
    re.I,
)
_EMAIL = re.compile(r"[\w.+-]+\s?@\s?[\w-]+(?:\.[\w-]+)+")
_PAN = re.compile(r"\b[A-Z]{5}\d{4}[A-Z]\b", re.I)
_LONG_NUMBER = re.compile(r"(?<![\w])\+?\(?\d(?:[\s().-]{0,2}\d){8,18}(?!\w)")
_INDIC_DIGITS = str.maketrans("०१२३४५६७८९", "0123456789")
_PUBLIC_DIGITS = re.sub(r"\D", "", PUBLIC_PHONE)[-10:]


def language(text: str) -> str:
    if not re.search(r"[\u0900-\u097F]", text):
        return "en"
    marathi = r"(?:आहे|आहेत|आणि|काय|कोण|कोणत्या|कुठे|कसा|कशी|मला|तुमच्या|सांगा|द्या|नाव|यादी)"
    return "mr" if "ळ" in text or re.search(rf"(?:^|\s){marathi}(?=\s|[?.,।]|$)", text) else "hi"


def _mask(text: str, keep_public_phone: bool) -> str:
    """Replace emails, PAN numbers and long numbers (phone, Aadhaar, card)."""
    def number(m: re.Match) -> str:
        digits = re.sub(r"\D", "", m.group())
        if keep_public_phone and digits in (_PUBLIC_DIGITS, "91" + _PUBLIC_DIGITS, "0" + _PUBLIC_DIGITS):
            return PUBLIC_PHONE
        return "[removed]"

    ascii_text = text.translate(_INDIC_DIGITS)  # same length, so positions still match
    out, last = [], 0
    spans = [(m.start(), m.end(), number(m)) for m in _LONG_NUMBER.finditer(ascii_text)]
    for start, end, new in spans:
        out += [text[last:start], new]
        last = end
    text = "".join(out) + text[last:]
    text = _EMAIL.sub(CONTACT_URL if keep_public_phone else "[removed]", text)
    return _PAN.sub("[removed]", text)


def clean_corpus(corpus: list[dict]) -> list[dict]:
    """Drop whole entries that look internal, and mask contact details in the rest."""
    return [
        {**e, "text": _mask(e["text"], True)}
        for e in corpus
        if not _INTERNAL.search(e["topic"] + " " + e["text"])
    ]


def check_question(question: str) -> tuple[str, str | None]:
    """Return (question safe to send, refusal to show instead or None)."""
    question = question.strip()
    if len(question) > MAX_QUESTION:
        return question[:80] + " …", f"Please keep your question under {MAX_QUESTION} characters."
    safe = _mask(question, False)
    if _ASKS_INTERNAL.search(safe):
        return safe, REFUSAL[language(question)]
    return safe, None


def is_internal(text: str) -> bool:
    return bool(_INTERNAL.search(text))


def check_answer(answer: str, question: str) -> str:
    """Block internal content, and mask any contact detail that is not public."""
    if is_internal(answer):
        return REFUSAL[language(question)]
    return _mask(answer, True)


class RateLimiter:
    """At most `per_window` questions in `window` seconds, and `total` per visit."""

    def __init__(self, per_window: int = 8, window: int = 60, total: int = 50):
        self.per_window, self.window, self.total = per_window, window, total
        self.times: list[float] = []
        self.count = 0

    def problem(self) -> str | None:
        now = time.time()
        self.times = [t for t in self.times if now - t < self.window]
        if self.count >= self.total:
            return f"You have reached the limit for this visit. Please call {PUBLIC_PHONE}."
        if len(self.times) >= self.per_window:
            return "You are asking very quickly. Please wait a minute and try again."
        self.times.append(now)
        self.count += 1
        return None


class DailyLimit:
    """Questions per day for all visitors together, so Azure costs stay capped."""

    def __init__(self, total: int = 1000):
        self.total, self.day, self.count = total, "", 0

    def problem(self) -> str | None:
        today = time.strftime("%Y-%m-%d")
        if today != self.day:
            self.day, self.count = today, 0
        self.count += 1
        return f"The assistant is very busy today. Please call {PUBLIC_PHONE}." if self.count > self.total else None
