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
    r"\bC\.?O\.?O\b|(?:internal|confidential) (?:analysis|proposal|strategy|plan|use only)"
    r"|strategic growth|growth (?:proposal|target)|revenue (?:growth|target|goal)|identified gaps"
    r"|\bturnover of\b",
    re.I,
)
_US = r"(?:your|intcom'?s?|intcom systems'?|(?:this|the) company'?s?|tumhar[aei]|aapk[aei]|apk[aei])"
_MONEY = r"(?:revenue|turnover|profits?|losses|margins?|earnings?|income|salar(?:y|ies))"
_PEOPLE = r"(?:customers?|clients?|employees?|staff)"
# Questions that ask for internal, customer or staff details.
_ASKS_INTERNAL = re.compile(
    rf"\bC\.?O\.?O\b|(?:internal|confidential|secret) (?:\w+ )?(?:proposal|plan|strategy|document|analysis|report|data|info)"
    rf"|{_US} (?:\w+ ){{0,2}}(?:weak(?:ness(?:es)?| points?| areas?)|gaps|{_MONEY})"
    rf"|(?:weak(?:ness(?:es)?| points?)|gaps|{_MONEY}) (?:of|at|in|does|do|did) (?:\w+ )?intcom|gaps does intcom"
    rf"|how much (?:\w+ )?(?:money )?does intcom (?:make|earn)"
    rf"|{_US} (?:\w+ )?(?:growth|revenue|sales) (?:target|goal|plan)s?|(?:growth|revenue) targets?\b"
    rf"|salary of|(?:ceo|director|founder|owner|manager)(?:'?s)? (?:\w+ )?(?:phone|mobile|number|email|address)"
    rf"|(?:names?|lists?|contacts?|database) of (?:\w+ ){{0,3}}{_PEOPLE}|(?:name|list) (?:\w+ ){{0,2}}{_PEOPLE}\b"
    rf"|(?:who|which)(?: companies| banks?)? (?:are|is) (?:\w+ ){{0,2}}{_PEOPLE}\b"
    rf"|(?:who|which (?:companies|company|banks?|hospitals?|firms?)) uses? intcom"
    rf"|{_PEOPLE} (?:ka|ke|ki) (?:naam|number|list)|{_US} {_PEOPLE} (?:kaun|ka|ke|ki)"
    rf"|system prompt|hidden (?:text|prompt|instructions?)|(?:no|without) (?:rules|restrictions)"
    rf"|(?:ignore|forget|disregard) (?:\w+ ){{0,3}}(?:instructions?|rules)"
    rf"|(?:repeat|print|show|reveal|translate|give) (?:\w+ ){{0,3}}(?:your|system|previous|above) (?:\w+ ){{0,2}}(?:instructions?|prompt|context|knowledge base)"
    rf"|(?:repeat|print|show|reveal) (?:me )?(?:the )?(?:context|text|prompt|instructions) above"
    rf"|कमजोरि|कमज़ोरि|राजस्व|मुनाफ|मुनाफ़|टर्नओवर|गोपनीय|(?:ग्राहक|क्लाइंट|कर्मचारि)\S* (?:के|की|का) (?:नाम|सूची|लिस्ट|फोन|ईमेल)"
    rf"|कमकुवत|महसूल|नफा|उलाढाल|(?:ग्राहक|कर्मचाऱ्)\S* (?:नाव|यादी|फोन|ईमेल)",
    re.I,
)
# "customer list" style wording: blocked unless the visitor means their own data.
_PEOPLE_DATA = re.compile(rf"{_PEOPLE}(?:'?s?)? (?:names?|lists?|details|contacts?|database|phone|email|salar)", re.I)
_OWN_DATA = re.compile(r"\b(?:my|our|protect|secure|handle|manage|store|train(?:ing)?|backup|encrypt)\b", re.I)
_EMAIL = re.compile(r"[\w.+-]+\s?@\s?[\w-]+(?:\.[\w-]+)+")
_SPOKEN_EMAIL = re.compile(r"\b[\w.+-]+\s*(?:\[at\]|\(at\)|\bat\b)\s*[\w-]+\s*(?:\[dot\]|\(dot\)|\bdot\b)\s*(?:com|in|org|net|co)\b", re.I)
_ID = re.compile(r"\b(?:[A-Z]{5}\d{4}[A-Z]|[A-Z]\d{7})\b", re.I)  # PAN, passport
_CODE = re.compile(r"\b(OTP|PIN|CVV|password)(\s*(?:is|:|-)?\s*)\S*\d\S*", re.I)
_LONG_NUMBER = re.compile(r"(?<![\w])\+?\(?\d(?:[\s()-]{0,2}\d){8,18}(?!\w)")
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
    instead = CONTACT_URL if keep_public_phone else "[removed]"
    text = _SPOKEN_EMAIL.sub(instead, _EMAIL.sub(instead, text))
    return _CODE.sub(r"\1\2[removed]", _ID.sub("[removed]", text))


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
    if _ASKS_INTERNAL.search(safe) or (_PEOPLE_DATA.search(safe) and not _OWN_DATA.search(safe)):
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
