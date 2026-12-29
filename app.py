"""
Intcom Systems RAG Chatbot — voice + text, answered by Grok on Azure
Run:  streamlit run app.py --server.port 8530
"""
from __future__ import annotations
import html
import json
import re
import sys
import uuid
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

sys.path.insert(0, str(Path(__file__).parent))
from config import SAMPLE_QUESTIONS, grok_settings
from intcom_corpus import CORPUS

voice_input = components.declare_component("voice_input", path=str(Path(__file__).parent / "voice_input"))

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Intcom Systems | AI Assistant",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="expanded",
)

GROK_API_KEY, GROK_BASE_URL, GROK_DEPLOYMENT = grok_settings()

# ── CSS ───────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
* { box-sizing: border-box; }

[data-testid="stAppViewContainer"] {
    background: #F5F7FA;
    font-family: "Segoe UI", system-ui, -apple-system, sans-serif;
}
[data-testid="stHeader"] { display: none !important; }
.block-container { padding: 0 1rem 2rem !important; }
section[data-testid="stSidebar"] .block-container { padding: 0.5rem 1rem 1rem !important; }

/* ── Navbar ── */
.ic-navbar {
    background: #0D2B55;
    padding: 0 2rem;
    display: flex; align-items: center; justify-content: space-between;
    height: 60px;
    margin: -1rem -1rem 0;
    box-shadow: 0 2px 8px rgba(0,0,0,0.2);
    position: sticky; top: 0; z-index: 999;
}
.ic-logo-pill {
    background: #0087D4; color: #fff;
    font-size: 0.72rem; font-weight: 800; letter-spacing: 1.5px;
    padding: 0.28rem 0.75rem; border-radius: 4px; text-transform: uppercase;
}
.ic-logo-sub { color: #7CB0D4; font-size: 0.7rem; margin-left: 0.6rem; }
.ic-nav-right { color: #7CB0D4; font-size: 0.72rem; text-align: right; line-height: 1.65; }
.ic-nav-right b { color: #FF6B2B; }

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: #FFFFFF !important;
    border-right: 1px solid #E2E8F0 !important;
}
.sb-logo {
    background: #0D2B55; margin: -0.5rem -1rem 0;
    padding: 1rem 1.25rem; display: flex; align-items: center; gap: 0.6rem;
}
.sb-sec {
    font-size: 0.62rem; font-weight: 700; letter-spacing: 1.5px;
    text-transform: uppercase; color: #94A3B8;
    padding: 1rem 0 0.35rem; border-bottom: 1px solid #F1F5F9; margin-bottom: 0.5rem;
}
.ic-stat-row { display: flex; gap: 0.5rem; margin-bottom: 0.5rem; }
.ic-stat {
    flex:1; background:#F8FAFC; border:1px solid #E2E8F0;
    border-radius:8px; padding:0.55rem 0.4rem; text-align:center;
}
.ic-stat .sv { font-size:1.25rem; font-weight:800; color:#0D2B55; line-height:1; }
.ic-stat .sl { font-size:0.58rem; color:#94A3B8; text-transform:uppercase; letter-spacing:1px; margin-top:2px; }
.ic-partner {
    display:inline-block; background:#F1F5F9; border:1px solid #E2E8F0;
    border-radius:4px; padding:0.18rem 0.45rem; font-size:0.62rem;
    font-weight:600; color:#475569; margin:2px;
}

/* question buttons */
[data-testid="stButton"] > button {
    background: #FFFFFF !important; border: 1px solid #E2E8F0 !important;
    color: #334155 !important; border-radius: 6px !important;
    font-size: 0.77rem !important; text-align: left !important;
    padding: 0.42rem 0.75rem !important; width: 100% !important;
    margin-bottom: 3px !important; font-weight: 400 !important;
    transition: all 0.12s ease; line-height: 1.4 !important;
}
[data-testid="stButton"] > button:hover {
    background: #EFF6FF !important; border-color: #0087D4 !important;
    color: #0D2B55 !important;
}
.ic-clear button {
    background: #FFF5F5 !important; border: 1px solid #FED7D7 !important;
    color: #C53030 !important; font-size: 0.74rem !important;
}

/* ── Main ── */
.ic-wrap { max-width: 920px; margin: 1.25rem auto 0; padding: 0 0.75rem; }
.ic-page-hdr { display:flex; align-items:center; gap:0.75rem; margin-bottom:0.9rem; }
.ic-page-icon {
    width:40px; height:40px; background:#0087D4; border-radius:10px;
    display:flex; align-items:center; justify-content:center;
    color:white; font-size:1.1rem; flex-shrink:0;
}
.ic-page-hdr h2 { margin:0!important; font-size:1.2rem!important; font-weight:700!important; color:#0D2B55!important; }
.ic-page-hdr p  { margin:0!important; font-size:0.78rem!important; color:#64748B!important; }

.ic-kb-badge {
    display:inline-flex; align-items:center; gap:0.4rem;
    background:#EFF6FF; border:1px solid #BFDBFE; border-radius:20px;
    padding:0.18rem 0.7rem; font-size:0.7rem; color:#1D4ED8; font-weight:500;
    margin-bottom:0.9rem;
}

/* chat window */
.ic-chat-win {
    background:#FFFFFF; border:1px solid #E2E8F0; border-radius:12px;
    min-height:400px; max-height:500px; overflow-y:auto;
    padding:1.1rem; margin-bottom:0.6rem; scroll-behavior:smooth;
}
.ic-chat-win::-webkit-scrollbar { width:4px; }
.ic-chat-win::-webkit-scrollbar-thumb { background:#CBD5E1; border-radius:4px; }

/* empty state */
.ic-empty {
    display:flex; flex-direction:column; align-items:center;
    justify-content:center; min-height:340px; color:#94A3B8; gap:0.65rem;
}
.ic-empty-icon {
    width:52px; height:52px; background:#F1F5F9; border-radius:14px;
    display:flex; align-items:center; justify-content:center; font-size:1.4rem;
}

/* messages */
.ic-row-u { display:flex; justify-content:flex-end; margin-bottom:0.9rem; align-items:flex-end; gap:0.5rem; }
.ic-row-b { display:flex; justify-content:flex-start; margin-bottom:0.9rem; align-items:flex-start; gap:0.5rem; }
.ic-av {
    width:30px; height:30px; border-radius:7px;
    display:flex; align-items:center; justify-content:center;
    font-size:0.65rem; font-weight:700; flex-shrink:0;
}
.ic-av-b { background:#0D2B55; color:#fff; }
.ic-av-u { background:#0087D4; color:#fff; }
.ic-bub-u {
    background:#0087D4; color:#fff;
    border-radius:14px 14px 3px 14px; padding:0.6rem 0.9rem;
    max-width:70%; font-size:0.86rem; line-height:1.55;
    box-shadow:0 1px 3px rgba(0,135,212,0.25);
}
.ic-bub-b {
    background:#F8FAFC; color:#1E293B;
    border:1px solid #E2E8F0; border-radius:14px 14px 14px 3px;
    padding:0.7rem 0.95rem; max-width:82%;
    font-size:0.86rem; line-height:1.6;
}
.ic-bub-b ul  { margin:0.35rem 0 0.35rem 1.1rem; padding:0; }
.ic-bub-b li  { margin-bottom:0.18rem; }
.ic-bub-b strong { color:#0D2B55; }
.ic-bub-b code { background:#EFF6FF; color:#1D4ED8; padding:0.1rem 0.3rem;
                  border-radius:3px; font-size:0.82rem; }
.ic-src-row { margin-top:0.55rem; display:flex; flex-wrap:wrap; gap:3px; }
.ic-src {
    background:#EFF6FF; border:1px solid #BFDBFE; border-radius:4px;
    padding:0.08rem 0.45rem; font-size:0.62rem; color:#1D4ED8; font-weight:500;
}

/* mode indicator chips */
.ic-mode-chip {
    display:inline-flex; align-items:center; gap:0.3rem;
    background:#FFF7ED; border:1px solid #FED7AA; border-radius:4px;
    padding:0.08rem 0.5rem; font-size:0.62rem; color:#C2410C; font-weight:500;
    margin-bottom:0.5rem;
}

/* input area card */
.ic-input-card {
    background:#FFFFFF; border:1px solid #E2E8F0; border-radius:12px;
    padding:0.85rem 1rem; margin-bottom:0.4rem;
}
.ic-input-label {
    font-size:0.65rem; font-weight:600; color:#94A3B8;
    text-transform:uppercase; letter-spacing:1px; margin-bottom:0.4rem;
}
[data-testid="stTextInput"] input {
    background:#F8FAFC !important; border:1px solid #E2E8F0 !important;
    color:#1E293B !important; font-size:0.875rem !important;
    border-radius:7px !important; padding:0.6rem 0.9rem !important;
}
[data-testid="stTextInput"] input:focus {
    border-color:#0087D4 !important; box-shadow:0 0 0 2px rgba(0,135,212,0.12) !important;
}
/* fallback / representative card */
.ic-rep-card {
    margin-top:0.65rem;
    background:#FFF7ED; border:1px solid #FED7AA; border-radius:10px;
    padding:0.75rem 0.95rem; display:flex; align-items:center;
    gap:0.9rem; flex-wrap:wrap;
}
.ic-rep-icon {
    width:36px; height:36px; border-radius:9px;
    background:#FF6B2B; display:flex; align-items:center;
    justify-content:center; font-size:1rem; flex-shrink:0;
}
.ic-rep-text { flex:1; min-width:120px; }
.ic-rep-text strong { font-size:0.8rem; color:#9A3412; display:block; }
.ic-rep-text span   { font-size:0.7rem; color:#C2410C; }
.ic-rep-actions { display:flex; gap:0.5rem; flex-wrap:wrap; }
.ic-rep-call {
    display:inline-flex; align-items:center; gap:0.35rem;
    background:#FF6B2B; color:#fff; text-decoration:none;
    border-radius:7px; padding:0.42rem 0.9rem;
    font-size:0.75rem; font-weight:700; white-space:nowrap;
}
.ic-rep-call:hover { background:#EA580C; }
.ic-rep-mail {
    display:inline-flex; align-items:center; gap:0.35rem;
    background:#fff; color:#9A3412; text-decoration:none;
    border:1px solid #FED7AA; border-radius:7px; padding:0.42rem 0.9rem;
    font-size:0.75rem; font-weight:600; white-space:nowrap;
}
.ic-rep-mail:hover { background:#FFF1E6; }

/* image preview */
.ic-img-preview {
    border:1px solid #BFDBFE; border-radius:8px; overflow:hidden;
    display:inline-block; margin-top:0.4rem;
}

/* audio / file uploader tweaks */
[data-testid="stAudioInput"] > div { border-radius:8px !important; }
[data-testid="stFileUploader"] > div { border-radius:8px !important; }
[data-testid="stFileUploader"] [data-testid="stFileUploaderDropzone"] {
    border:1.5px dashed #CBD5E1 !important; border-radius:8px !important;
    background:#F8FAFC !important; padding:0.6rem !important;
}

/* sample question chips */
.ic-chips-wrap {
    margin: 0.6rem 0 0.75rem;
    padding: 0.65rem 0.75rem 0.5rem;
    background: #FFFFFF; border: 1px solid #E2E8F0; border-radius: 10px;
}
.ic-chips-label {
    font-size:0.6rem; font-weight:700; color:#94A3B8;
    text-transform:uppercase; letter-spacing:1.2px; margin-bottom:0.45rem;
}
.ic-chips-wrap [data-testid="stButton"] > button {
    background: #EFF6FF !important;
    border: 1px solid #BFDBFE !important;
    color: #1D4ED8 !important;
    border-radius: 20px !important;
    font-size: 0.69rem !important;
    padding: 0.28rem 0.65rem !important;
    width: auto !important;
    text-align: center !important;
    font-weight: 500 !important;
    margin-bottom: 4px !important;
    white-space: normal !important;
    line-height: 1.35 !important;
}
.ic-chips-wrap [data-testid="stButton"] > button:hover {
    background: #DBEAFE !important;
    border-color: #93C5FD !important;
    color: #1E40AF !important;
}

/* footer */
.ic-footer { text-align:center; font-size:0.67rem; color:#94A3B8; margin-top:0.4rem; }
.ic-footer a { color:#0087D4; text-decoration:none; }
</style>
""", unsafe_allow_html=True)


# ── Resource loading ──────────────────────────────────────────────────────────
@st.cache_resource(show_spinner=False)
def load_grok(api_key: str, base_url: str):
    from openai import OpenAI
    return OpenAI(api_key=api_key, base_url=base_url, timeout=60)


# ── Helpers ───────────────────────────────────────────────────────────────────
def _md_to_html(text: str) -> str:
    """Minimal markdown → HTML for chat bubble rendering."""
    text = html.escape(text, quote=False)
    # Bold
    text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
    # Bullets
    lines, out, in_ul = text.split('\n'), [], False
    for line in lines:
        stripped = line.lstrip()
        if stripped.startswith(('- ', '* ', '• ')):
            if not in_ul:
                out.append('<ul>')
                in_ul = True
            out.append(f'<li>{stripped[2:]}</li>')
        else:
            if in_ul:
                out.append('</ul>')
                in_ul = False
            out.append(line + '<br>' if line.strip() else '<br>')
    if in_ul:
        out.append('</ul>')
    return ''.join(out).removesuffix('<br>')


def _speech_text(text: str) -> str:
    """Strip markdown so the voice doesn't read out symbols."""
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"^\s*(?:[-*•]|#+)\s+", "", text, flags=re.M)
    return re.sub(r"[*`#]", "", text).strip()


def voice_player(text: str, answer_id: str, autoplay: bool) -> None:
    """Speak an answer with the browser's own voice (free, no extra API calls)."""
    data = json.dumps(
        {"text": _speech_text(text), "id": answer_id, "autoplay": autoplay}
    ).replace("<", "\\u003c")
    st.iframe("""
<style>
  body { margin:0; font-family:"Segoe UI",system-ui,sans-serif; }
  button { background:#EFF6FF; border:1px solid #BFDBFE; color:#1D4ED8;
           border-radius:6px; padding:6px 12px; font-size:12px; cursor:pointer; }
  #note { font-size:12px; color:#C2410C; }
</style>
<span id="btns" hidden>
  <button id="play">🔊 Play answer</button> <button id="stop">⏹ Stop</button>
</span>
<span id="note"></span>
<script>
const d = __DATA__, top_ = window.parent, synth = top_.speechSynthesis;
const note = document.getElementById("note");
// Hindi and Marathi share a script, so tell them apart by common words.
function indianLang(t) {
  const words = t.split(/[^\\u0900-\\u097F]+/);
  const count = list => words.filter(w => list.includes(w)).length;
  const mr = count(["आहे","आहेत","आणि","किंवा","साठी","नाही","तुम्ही","आम्ही","मध्ये","करा","देते","येथे","खालील","कसा","हे"])
           + (t.match(/ळ/g) || []).length;
  const hi = count(["है","हैं","और","या","के","की","का","में","से","को","नहीं","लिए","आप","करें","पर"]);
  return mr > hi ? "mr-IN" : "hi-IN";
}
const local = indianLang(d.text);
function voiceFor(lang) {
  const all = synth.getVoices();
  const find = l => {
    const m = all.filter(v => v.lang.replace("_", "-").toLowerCase().startsWith(l));
    return m.find(v => /natural|google/i.test(v.name)) || m[0];
  };
  // No Marathi voice on this computer: a Hindi voice can still read the script.
  return find(lang.toLowerCase()) || (lang === "mr-IN" ? find("hi") : null);
}
function speak() {
  hush();
  if (synth.getVoices().length) { say(); return; }
  // Browsers load their voice list late; wait for it, but not for long.
  let done = false;
  const go = () => { if (!done) { done = true; say(); } };
  synth.addEventListener("voiceschanged", go, { once: true });
  setTimeout(go, 1000);
}
function say() {
  // Short pieces: Chrome cuts off long utterances after about 15 seconds.
  const parts = d.text.split(/(?<=[.!?।])\\s+|\\n+/).filter(p => p.trim());
  // One at a time, so a sentence that fails can be retried in the right order.
  // __icRun changes when speech is stopped or replaced, which ends this run.
  const run = top_.__icRun = Math.random();
  const next = (i, retried) => {
    if (i >= parts.length || top_.__icRun !== run) return;
    const p = parts[i];
    const u = top_.__icUtterance = new top_.SpeechSynthesisUtterance(p);
    u.lang = /[\\u0900-\\u097F]/.test(p) ? local : "en-IN";
    const v = voiceFor(u.lang);
    if (v) { u.voice = v; u.lang = v.lang; }
    u.onend = () => next(i + 1, false);
    u.onerror = e => {
      if (e.error === "canceled" || e.error === "interrupted" || e.error === "not-allowed") return;
      if (retried) next(i + 1, false);
      else setTimeout(() => next(i, true), 300);
    };
    synth.speak(u);
  };
  next(0, false);
}
function hush() { top_.__icRun = 0; synth.cancel(); }
if (!synth) {
  note.textContent = "This browser cannot speak answers.";
} else {
  document.getElementById("play").onclick = speak;
  document.getElementById("stop").onclick = hush;
  // Go quiet when the user clears the chat.
  top_.document.addEventListener("click", e => {
    if (e.target.closest('.st-key-clear')) hush();
  }, true);
  if (d.text) {
    document.getElementById("btns").hidden = false;
    if (d.autoplay && top_.__icSpoken !== d.id) { top_.__icSpoken = d.id; speak(); }
  }
}
</script>""".replace("__DATA__", data), height=40)


_STOP = set("a an and are at by can do does for from how i in intcom is it of on or our "
            "systems the their they to us we what where which who with you your".split())


def _topics(question: str, answer: str, n: int = 3) -> list[str]:
    """Knowledge-base topics that share the most words with the question and answer."""
    def words(t):
        return set(re.findall(r"\w{3,}", t.lower())) - _STOP
    q, a = words(question), words(answer)
    scored = []
    for e in CORPUS:
        w = words(e["topic"] + " " + e["text"])
        scored.append((3 * len(q & w) + len(a & w), e["topic"]))
    scored.sort(key=lambda x: -x[0])
    return list(dict.fromkeys(t for score, t in scored[:n] if score))


def rag_answer(question: str, client) -> dict:
    """Answer from the knowledge base. It is small, so Grok gets all of it."""
    context = "\n\n---\n\n".join(f"[{e['topic']}]\n{e['text']}" for e in CORPUS)
    system = (
        "You are the official AI voice assistant for Intcom Systems, Mumbai's authorised Microsoft, "
        "Adobe, Sophos and Palo Alto Networks reseller with 28+ years of IT integration experience "
        "and 500+ enterprise clients.\n\n"
        "Answer using ONLY the context below. Your answer is read aloud, so be specific, professional "
        "and brief. Use short bullet points only for lists. Reply in the language of the question. "
        "If context is insufficient, direct the user to sales@intcomsystems.com or +91 9987034227.\n\n"
        f"KNOWLEDGE BASE CONTEXT:\n{context}"
    )
    resp = client.chat.completions.create(
        model=GROK_DEPLOYMENT,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": question},
        ],
    )
    answer = (resp.choices[0].message.content or "").strip()
    if not answer:
        raise RuntimeError("Grok returned an empty answer. Please ask again.")
    # Detect when the model itself says it can't help → route to representative
    _fallback_signals = (
        "don't have information",
        "do not have information",
        "not in my knowledge",
        "cannot answer",
        "unable to answer",
        "not available in",
        "i don't have enough",
        "i do not have enough",
        "please contact",
        "reach out to",
    )
    is_fallback = any(sig in answer.lower() for sig in _fallback_signals)
    return {"answer": answer, "sources": _topics(question, answer), "fallback": is_fallback}


# ── Session state ─────────────────────────────────────────────────────────────
for k, v in [("messages", []), ("pending_q", ""), ("last_voice_id", None)]:
    if k not in st.session_state:
        st.session_state[k] = v


# ══════════════════════════════════════════════════════════════════════════════
# SIDEBAR
# ══════════════════════════════════════════════════════════════════════════════
with st.sidebar:
    st.markdown("""
    <div class="sb-logo">
      <div style="background:#0087D4;border-radius:4px;padding:0.28rem 0.6rem;
                  font-size:0.68rem;font-weight:800;color:#fff;letter-spacing:1.2px;">INTCOM</div>
      <div>
        <div style="color:#fff;font-size:0.8rem;font-weight:700;">Intcom Systems</div>
        <div style="color:#7CB0D4;font-size:0.63rem;margin-top:1px;">AI Knowledge Assistant</div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="sb-sec">Company at a Glance</div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="ic-stat-row">
      <div class="ic-stat"><div class="sv">28+</div><div class="sl">Years</div></div>
      <div class="ic-stat"><div class="sv">500+</div><div class="sl">Clients</div></div>
    </div>
    <div class="ic-stat-row">
      <div class="ic-stat"><div class="sv">100%</div><div class="sl">Deployment</div></div>
      <div class="ic-stat"><div class="sv">10+</div><div class="sl">Partners</div></div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="sb-sec">Authorised Partners</div>', unsafe_allow_html=True)
    st.markdown("""
    <div style="font-size:0.72rem;color:#334155;line-height:2;">
      Microsoft &nbsp;·&nbsp; Adobe &nbsp;·&nbsp; Palo Alto<br>
      Sophos &nbsp;·&nbsp; Fortinet &nbsp;·&nbsp; Checkpoint<br>
      Forcepoint &nbsp;·&nbsp; TeamViewer
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div style="margin-top:0.6rem;" class="ic-clear">', unsafe_allow_html=True)
    if st.button("Clear conversation", key="clear"):
        st.session_state.messages  = []
        st.session_state.pending_q = ""
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("""
    <div style="margin-top:1rem;padding:0.7rem;background:#F8FAFC;
                border:1px solid #E2E8F0;border-radius:8px;">
      <div style="font-size:0.6rem;font-weight:700;color:#94A3B8;
                  text-transform:uppercase;letter-spacing:1px;margin-bottom:0.35rem;">Contact Sales</div>
      <div style="font-size:0.71rem;color:#334155;line-height:1.85;">
        📧 <a href="mailto:sales@intcomsystems.com" style="color:#0087D4;text-decoration:none;">
          sales@intcomsystems.com</a><br>
        📞 <a href="tel:+919987034227" style="color:#0087D4;text-decoration:none;font-weight:600;">
          +91 9987034227</a><br>
        📍 Andheri East, Mumbai
      </div>
      <a href="tel:+919987034227" style="
          display:block; margin-top:0.6rem;
          background:#FF6B2B; color:#fff; text-align:center;
          border-radius:6px; padding:0.45rem 0.5rem;
          font-size:0.73rem; font-weight:700; text-decoration:none;
          letter-spacing:0.3px;">
        📞 Call Sales Now
      </a>
    </div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# MAIN
# ══════════════════════════════════════════════════════════════════════════════

# Navbar
st.markdown("""
<div class="ic-navbar">
  <div style="display:flex;align-items:center;gap:0.6rem;">
    <div class="ic-logo-pill">Intcom Systems</div>
    <span class="ic-logo-sub">Integrating World Class Technology Platforms for Real Business Impact</span>
  </div>
  <div style="display:flex;align-items:center;gap:0.9rem;">
    <div class="ic-nav-right">
      <a href="mailto:sales@intcomsystems.com"
         style="color:#7CB0D4;text-decoration:none;font-size:0.7rem;">
        sales@intcomsystems.com</a>
    </div>
    <a href="tel:+919987034227" style="
        background:#FF6B2B; color:#fff; text-decoration:none;
        border-radius:5px; padding:0.32rem 0.85rem;
        font-size:0.75rem; font-weight:700; letter-spacing:0.3px;
        white-space:nowrap;">
      📞 +91 9987034227
    </a>
  </div>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="ic-wrap">', unsafe_allow_html=True)

# Header
st.markdown("""
<div class="ic-page-hdr">
  <div class="ic-page-icon">💬</div>
  <div>
    <h2>AI Knowledge Assistant</h2>
    <p>Ask by voice or text, or pick a question — powered by Grok</p>
  </div>
</div>
""", unsafe_allow_html=True)

# Load resources
_missing = [k for k, v in (("GROK_API_KEY", GROK_API_KEY), ("GROK_BASE_URL", GROK_BASE_URL),
                           ("GROK_DEPLOYMENT", GROK_DEPLOYMENT)) if not v]
if _missing:
    st.error(f"Missing settings: {', '.join(_missing)}. On Streamlit Cloud, add them under "
             "Manage app → Settings → Secrets, then refresh this page. On your own computer, add them "
             "to the env file next to app.py or in Desktop/Research, then refresh.")
    st.stop()
grok = load_grok(GROK_API_KEY, GROK_BASE_URL)

st.markdown(
    f'<div class="ic-kb-badge">🔍 {len(CORPUS)} topics · intcomsystems.com · Grok</div>',
    unsafe_allow_html=True,
)

# ── Chat window ───────────────────────────────────────────────────────────────
st.markdown('<div class="ic-chat-win">', unsafe_allow_html=True)

if not st.session_state.messages:
    st.markdown("""
    <div class="ic-empty">
      <div class="ic-empty-icon">💬</div>
      <p style="font-size:0.9rem;font-weight:600;color:#64748B;margin:0;">
        Ask anything about Intcom Systems</p>
      <p style="font-size:0.76rem;margin:0;">
        Tap the mic and speak, type below, or click a suggested question</p>
    </div>
    """, unsafe_allow_html=True)

for msg in st.session_state.messages:
    if msg["role"] == "user":
        content = html.escape(msg["content"], quote=False)
        img_html = ""
        if msg.get("image_b64"):
            mime = msg.get("image_mime", "image/jpeg")
            img_html = (
                f'<div class="ic-img-preview">'
                f'<img src="data:{mime};base64,{msg["image_b64"]}" '
                f'style="max-width:200px;max-height:160px;display:block;" /></div><br>'
            )
        if msg.get("voice"):
            content = f'🎙 <em>{content}</em>'
        st.markdown(f"""
        <div class="ic-row-u">
          <div class="ic-bub-u">{img_html}{content}</div>
          <div class="ic-av ic-av-u">You</div>
        </div>""", unsafe_allow_html=True)
    else:
        srcs = "".join(f'<span class="ic-src">{s}</span>' for s in msg.get("sources", []))
        src_row = f'<div class="ic-src-row">{srcs}</div>' if srcs else ""
        rep_card = ""
        if msg.get("fallback"):
            rep_card = """
            <div class="ic-rep-card">
              <div class="ic-rep-icon">📞</div>
              <div class="ic-rep-text">
                <strong>Let's connect you with our team</strong>
                <span>Our specialists can answer this directly.</span>
              </div>
              <div class="ic-rep-actions">
                <a class="ic-rep-call" href="tel:+919987034227">📞 Call Now</a>
                <a class="ic-rep-mail" href="mailto:sales@intcomsystems.com">✉ Email Us</a>
              </div>
            </div>"""
        st.markdown(f"""
        <div class="ic-row-b">
          <div class="ic-av ic-av-b">IC</div>
          <div style="flex:1;min-width:0;">
            <div class="ic-bub-b">{_md_to_html(msg["content"])}{src_row}</div>
            {rep_card}
          </div>
        </div>""", unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)  # /ic-chat-win

# ── Sample question chips ─────────────────────────────────────────────────────
st.markdown('<div class="ic-chips-wrap">', unsafe_allow_html=True)
st.markdown('<div class="ic-chips-label">💡 Suggested Questions — click to ask</div>', unsafe_allow_html=True)
_chip_cols = st.columns(3)
for _i, _q in enumerate(SAMPLE_QUESTIONS):
    with _chip_cols[_i % 3]:
        if st.button(_q, key=f"sq_{_i}"):
            st.session_state.pending_q = _q
            st.rerun()
st.markdown("</div>", unsafe_allow_html=True)

# ── Input card ────────────────────────────────────────────────────────────────
st.markdown('<div class="ic-input-card">', unsafe_allow_html=True)

voice = voice_input(key="voice", default=None)
read_aloud = st.toggle("🔊 Read answers aloud", value=True, key="read_aloud")

_last = st.session_state.messages[-1] if st.session_state.messages else {}
if _last.get("role") != "assistant":
    _last = {}
voice_player(_last.get("content", ""), _last.get("id", ""), _last.get("speak", False))

typed_q = st.chat_input("Type your question here …")
if typed_q:
    st.session_state.pending_q = typed_q

st.markdown("</div>", unsafe_allow_html=True)  # /ic-input-card

# Footer + CTA
st.markdown("""
<div style="display:flex;align-items:center;justify-content:space-between;
            margin-top:0.5rem;flex-wrap:wrap;gap:0.5rem;">
  <div class="ic-footer" style="margin:0;">
    Grok ·
    <a href="https://intcomsystems.com" target="_blank">intcomsystems.com</a>
  </div>
  <a href="tel:+919987034227" style="
      display:inline-flex; align-items:center; gap:0.4rem;
      background:#0D2B55; color:#fff; text-decoration:none;
      border-radius:7px; padding:0.4rem 1rem;
      font-size:0.75rem; font-weight:600; letter-spacing:0.2px;">
    📞 &nbsp;Prefer to talk? Call +91 9987034227
  </a>
</div>
""", unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)  # /ic-wrap

# ── Handle submission ─────────────────────────────────────────────────────────
question = st.session_state.pending_q.strip()
is_voice = False

# The voice widget keeps returning its last result on reruns, so use each one once.
if voice and voice["id"] != st.session_state.last_voice_id:
    st.session_state.last_voice_id = voice["id"]
    if not question:
        question = voice["text"].strip()
        is_voice = True

if question:
    st.session_state.pending_q = ""
    try:
        with st.spinner("Finding the answer …"):
            result = rag_answer(question, grok)
    except Exception as e:
        hint = {
            "AuthenticationError": "Azure rejected the key. Check GROK_API_KEY in your Streamlit secrets or env file.",
            "NotFoundError": "Azure can't find this deployment. Check GROK_DEPLOYMENT and GROK_BASE_URL.",
            "APIConnectionError": "Can't reach Azure. Check GROK_BASE_URL and your internet connection.",
            "RateLimitError": "Azure's usage limit was reached. Wait a minute and try again.",
        }.get(type(e).__name__, str(e).replace(GROK_API_KEY, "***")[:300])
        st.error(f"Could not answer “{question}”. {hint}")
        st.stop()

    st.session_state.messages += [
        {"role": "user", "content": question, "voice": is_voice},
        {
            "role":     "assistant",
            "content":  result["answer"],
            "sources":  result["sources"],
            "fallback": result["fallback"],
            "id":       uuid.uuid4().hex,
            "speak":    read_aloud,
        },
    ]
    st.rerun()
