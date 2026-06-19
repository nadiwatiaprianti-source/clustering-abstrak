# -*- coding: utf-8 -*-
import warnings
warnings.filterwarnings("ignore")
import os, hashlib
import pandas as pd
import streamlit as st
import engine

st.set_page_config(
    page_title="Pengelompokan Abstrak Artikel Ilmiah",
    page_icon="\U0001f4da",
    layout="wide",
    initial_sidebar_state="collapsed",
)

PRIMARY    = "#1a2e4a"
ACCENT     = "#2563eb"
ACCENT_LT  = "#dbeafe"
ACCENT_MID = "#bfdbfe"
BG         = "#f0f4f8"
BORDER     = "#dde3ed"
TEXT       = "#0f172a"
MUTED      = "#64748b"
WHITE      = "#ffffff"

CSV_PATH = "contoh_korpus.csv"

st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');

html, body, [class*="css"] {{
    font-family: 'Inter', 'Segoe UI', system-ui, sans-serif !important;
    background-color: {BG} !important;
    color: {TEXT};
}}
.block-container {{
    padding-top: 2rem !important;
    padding-bottom: 3rem !important;
    max-width: 1180px !important;
}}
[data-testid="collapsedControl"] {{ display: none !important; }}
#MainMenu {{ visibility: hidden; }}
footer {{ visibility: hidden; }}
header[data-testid="stHeader"] {{ display: none !important; }}

/* ── input card ── */
.input-card {{
    background: {WHITE};
    border: 1px solid {BORDER};
    border-radius: 14px;
    padding: 2.8rem 2.8rem 2rem 2.8rem;
    box-shadow: 0 1px 4px rgba(0,0,0,0.06), 0 8px 28px rgba(0,0,0,0.05);
    margin-bottom: 1.4rem;
}}
.card-title {{
    text-align: center;
    font-weight: 800;
    font-size: 1.55rem;
    line-height: 1.3;
    margin: 0;
    letter-spacing: -0.03em;
}}
.field-label {{
    font-size: 0.72rem;
    font-weight: 700;
    color: {PRIMARY};
    text-transform: uppercase;
    letter-spacing: 0.08em;
    display: block;
    margin-bottom: 0.4rem;
}}
.field-hint {{
    font-size: 0.78rem;
    color: {MUTED};
    margin: 0 0 0.5rem 0;
    line-height: 1.5;
}}

/* ── textarea ── */
.stTextArea > div > div > textarea {{
    border: 1.5px solid {BORDER} !important;
    border-radius: 8px !important;
    background: #f8fafc !important;
    font-size: 0.875rem !important;
    font-family: 'Inter', sans-serif !important;
    color: {TEXT} !important;
    line-height: 1.65 !important;
    resize: vertical !important;
}}
.stTextArea > div > div > textarea:focus {{
    border-color: {ACCENT} !important;
    box-shadow: 0 0 0 3px rgba(37,99,235,0.1) !important;
    outline: none !important;
    background: {WHITE} !important;
}}

/* ── primary button ── */
.stButton > button {{
    background: {ACCENT} !important;
    color: {WHITE} !important;
    border: none !important;
    border-radius: 8px !important;
    font-family: 'Inter', sans-serif !important;
    font-weight: 600 !important;
    font-size: 0.9rem !important;
    padding: 0.75rem 1.6rem !important;
    letter-spacing: 0.015em !important;
    box-shadow: 0 2px 6px rgba(37,99,235,0.3) !important;
    transition: all 0.18s ease !important;
    width: 100% !important;
}}
.stButton > button:hover {{
    background: #1d4ed8 !important;
    box-shadow: 0 6px 18px rgba(37,99,235,0.38) !important;
    transform: translateY(-1px) !important;
}}
.stButton > button:active {{
    transform: translateY(0px) !important;
}}

/* ── result cards ── */
.result-card {{
    background: {WHITE};
    border: 1px solid {BORDER};
    border-radius: 14px;
    padding: 1.8rem 2rem 1.6rem 2rem;
    box-shadow: 0 1px 4px rgba(0,0,0,0.06), 0 8px 28px rgba(0,0,0,0.05);
}}
.result-card-hd {{
    color: {PRIMARY};
    font-weight: 700;
    font-size: 0.95rem;
    margin: 0 0 1.2rem 0;
    padding-bottom: 0.85rem;
    border-bottom: 1.5px solid {BORDER};
    line-height: 1.4;
    letter-spacing: -0.01em;
}}
.paper-item {{ margin-top: 0.4rem; }}
.paper-num {{
    color: {ACCENT};
    font-size: 0.68rem;
    font-weight: 700;
    margin-bottom: 0.5rem;
    text-transform: uppercase;
    letter-spacing: 0.09em;
    display: flex;
    align-items: center;
    gap: 0.35rem;
}}
.paper-num::before {{
    content: "";
    display: inline-block;
    width: 14px;
    height: 2px;
    background: {ACCENT};
    border-radius: 1px;
}}
.f-label {{
    font-size: 0.67rem;
    color: {MUTED};
    font-weight: 700;
    margin-bottom: 0.22rem;
    text-transform: uppercase;
    letter-spacing: 0.07em;
}}
.f-box {{
    border: 1px solid {BORDER};
    border-radius: 6px;
    padding: 0.48rem 0.72rem;
    font-size: 0.84rem;
    color: {TEXT};
    background: #f8fafc;
    word-break: break-word;
    margin-bottom: 0.65rem;
    line-height: 1.5;
    min-height: 2.1rem;
}}
.f-box-lg {{ min-height: 3.8rem; }}
hr.sep {{
    border: none;
    border-top: 1px solid {BORDER};
    margin: 0.9rem 0;
}}

/* ── upload screen ── */
.upload-card {{
    background: {WHITE};
    border: 1px solid {BORDER};
    border-radius: 14px;
    padding: 3rem 3rem 2.5rem 3rem;
    box-shadow: 0 1px 4px rgba(0,0,0,0.06), 0 8px 28px rgba(0,0,0,0.05);
    text-align: center;
}}
.upload-icon {{
    font-size: 2.8rem;
    margin-bottom: 1rem;
    display: block;
}}
.upload-title {{
    color: {PRIMARY};
    font-weight: 800;
    font-size: 1.3rem;
    margin: 0 0 0.5rem 0;
    letter-spacing: -0.02em;
}}
.upload-desc {{
    color: {MUTED};
    font-size: 0.85rem;
    line-height: 1.6;
    margin: 0 0 1.8rem 0;
}}
.upload-note {{
    color: {MUTED};
    font-size: 0.75rem;
    margin-top: 1rem;
    line-height: 1.5;
}}

/* ── expander ── */
.streamlit-expanderHeader {{
    font-size: 0.82rem !important;
    font-family: 'Inter', sans-serif !important;
    color: {MUTED} !important;
}}
</style>
""", unsafe_allow_html=True)


# ── Corpus loading ─────────────────────────────────────────────────────────────
@st.cache_data
def _load_csv(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    abs_col = next((c for c in df.columns if c.lower() in ("abstrak", "abstract", "text")), None)
    if abs_col:
        df = df.drop_duplicates(subset=[abs_col], keep="first")
    return df.reset_index(drop=True)

if "corpus" not in st.session_state:
    if os.path.exists(CSV_PATH):
        st.session_state["corpus"] = _load_csv(CSV_PATH)
    else:
        st.session_state["corpus"] = None

corpus = st.session_state["corpus"]

if "page" not in st.session_state:
    st.session_state["page"] = "input"


# ╔══════════════════════════════════════════════════════════════════════════════╗
# ║  SCREEN — Upload Data (tampil jika belum ada data)                          ║
# ╚══════════════════════════════════════════════════════════════════════════════╝
if corpus is None:
    _, center, _ = st.columns([1, 1.8, 1])
    with center:
        st.markdown("""
<div class="upload-card">
  <span class="upload-icon">📂</span>
  <h2 class="upload-title">Data Artikel Belum Tersedia</h2>
  <p class="upload-desc">
    Unggah file CSV berisi data artikel ilmiah Anda.<br>
    Pastikan CSV memiliki kolom: <strong>Judul</strong>, <strong>ABSTRAK</strong>, <strong>Keyword</strong>.
  </p>
</div>
""", unsafe_allow_html=True)

        up = st.file_uploader("Pilih file CSV", type=["csv"], label_visibility="collapsed")
        if up:
            try:
                nd = pd.read_csv(up)
                nd.to_csv(CSV_PATH, index=False)
                st.session_state["corpus"] = nd
                _load_csv.clear()
                st.success(f"✅ {len(nd)} artikel berhasil dimuat dan disimpan.")
                st.rerun()
            except Exception as exc:
                st.error(str(exc))

        st.markdown("""
<p class="upload-note">
  Data hanya perlu diunggah sekali. Sistem akan menyimpannya secara otomatis<br>
  sehingga tidak perlu diunggah ulang setiap kali membuka aplikasi.
</p>
""", unsafe_allow_html=True)

    st.stop()


# ── Column detection & model ───────────────────────────────────────────────────
all_cols = list(corpus.columns)

def _pick(*names: str):
    name_set = {n.lower() for n in names}
    for c in all_cols:
        if c.lower() in name_set:
            return c
    return None

col_abs = _pick("abstrak", "abstract", "text") or all_cols[0]
col_jud = _pick("judul", "title")
col_kw  = _pick("keyword", "keywords")

def get_model(df: pd.DataFrame, col: str):
    key = hashlib.md5("||".join(df[col].fillna("").astype(str)).encode()).hexdigest()
    if st.session_state.get("_mkey") != key:
        with st.spinner("Menyiapkan model clustering..."):
            st.session_state["_model"] = engine.fit_corpus(df, col)
            st.session_state["_mkey"]  = key
    return st.session_state["_model"]

model = get_model(corpus, col_abs)


# ╔══════════════════════════════════════════════════════════════════════════════╗
# ║  PAGE — Input                                                               ║
# ╚══════════════════════════════════════════════════════════════════════════════╝
if st.session_state["page"] == "input":

    _, center, _ = st.columns([1, 2.2, 1])
    with center:
        # Title card
        st.markdown(f"""
<div class="input-card">
  <h2 class="card-title" style="color:{ACCENT};">Pengelompokan Abstrak<br>Artikel Ilmiah</h2>
</div>
""", unsafe_allow_html=True)

        # Input label
        st.markdown("""
<span class="field-label">Input Abstrak</span>
""", unsafe_allow_html=True)

        text = st.text_area(
            "Input Abstrak",
            height=260,
            label_visibility="collapsed",
            placeholder="Tempel abstrak artikel ilmiah di sini...",
            key="q_abstrak",
        )
        go = st.button("Cek Pengelompokan Abstrak →", use_container_width=True, key="btn_go")

    if go:
        if not text.strip():
            _, c, _ = st.columns([1, 2.2, 1])
            with c:
                st.warning("Mohon tempel abstrak terlebih dahulu.")
        else:
            with st.spinner("Menganalisis abstrak..."):
                res = engine.assign_and_search(model, text, top_n=5)
            if res is None:
                _, c, _ = st.columns([1, 2.2, 1])
                with c:
                    st.warning("Abstrak terlalu pendek. Gunakan teks yang lebih panjang.")
            else:
                st.session_state["res"]        = res
                st.session_state["input_text"] = text
                st.session_state["page"]       = "result"
                st.rerun()



# ╔══════════════════════════════════════════════════════════════════════════════╗
# ║  PAGE — Hasil Pengelompokan                                                 ║
# ╚══════════════════════════════════════════════════════════════════════════════╝
elif st.session_state["page"] == "result":

    res       = st.session_state.get("res", {})
    cluster_n = res.get("cluster", "?")
    theme_str = res.get("theme", "-")
    n_members = res.get("n_members", 0)

    def _rel(sim: float):
        if sim >= 0.80:
            return "#1e3a8a", "Sangat Relevan"
        elif sim >= 0.60:
            return "#2563eb", "Relevan"
        elif sim >= 0.40:
            return "#60a5fa", "Cukup Relevan"
        else:
            return "#94a3b8", "Kurang Relevan"

    # ── Banner judul ──────────────────────────────────────────────────────────
    st.markdown(f"""
<div style="background:linear-gradient(135deg,#1a2e4a 0%,#2563eb 100%);
            border-radius:14px;padding:1.3rem 2rem;margin-bottom:1.6rem;
            text-align:center;
            box-shadow:0 4px 20px rgba(37,99,235,0.28)">
  <div style="color:white;font-size:1.25rem;font-weight:800;letter-spacing:-0.02em;line-height:1.3">
    Hasil Pengelompokan Abstrak Artikel Ilmiah
  </div>
</div>
""", unsafe_allow_html=True)

    left, right = st.columns([1, 1.65], gap="large")

    # ── Left: abstrak input ───────────────────────────────────────────────────
    with left:
        st.markdown("""
<div style="background:white;border:1px solid #dde3ed;border-radius:14px;
            padding:1.3rem 1.6rem 0.7rem 1.6rem;
            box-shadow:0 1px 4px rgba(0,0,0,0.06),0 6px 20px rgba(0,0,0,0.05);
            margin-bottom:0.5rem">
  <div style="color:#1a2e4a;font-weight:700;font-size:0.88rem;
              padding-bottom:0.7rem;border-bottom:1.5px solid #e2e8f0;
              display:flex;align-items:center;gap:0.55rem">
    <span style="display:inline-block;width:3px;height:16px;background:#2563eb;border-radius:2px"></span>
    Abstrak yang Dianalisis
  </div>
</div>
""", unsafe_allow_html=True)
        st.text_area(
            "abstrak echo",
            value=st.session_state.get("input_text", ""),
            height=290,
            label_visibility="collapsed",
            disabled=True,
            key="echo_abstrak",
        )

    # ── Right: paper cards ────────────────────────────────────────────────────
    with right:
        st.markdown(f"""
<div style="background:white;border:1px solid #dde3ed;border-radius:14px;
            padding:1.3rem 1.6rem 1rem 1.6rem;
            box-shadow:0 1px 4px rgba(0,0,0,0.06),0 6px 20px rgba(0,0,0,0.05);
            margin-bottom:0.8rem">
  <div style="color:#1a2e4a;font-weight:700;font-size:0.88rem;
              padding-bottom:0.7rem;margin-bottom:1rem;border-bottom:1.5px solid #e2e8f0;
              display:flex;align-items:center;gap:0.55rem">
    <span style="display:inline-block;width:3px;height:16px;background:#2563eb;border-radius:2px"></span>
    5 Artikel Paling Relevan
  </div>
""", unsafe_allow_html=True)

        hits = res.get("hits", [])
        html_parts: list[str] = []
        for rank, (idx, _sim) in enumerate(hits, 1):
            row       = model["df"].iloc[idx]
            judul     = str(row[col_jud]) if col_jud else f"Artikel #{int(idx)+1}"
            abstrak   = str(row[col_abs])
            abstrak_s = abstrak[:300] + ("..." if len(abstrak) > 300 else "")
            kw        = str(row[col_kw]) if col_kw else "—"
            dot_c, label = _rel(_sim)

            html_parts.append(f"""
<div style="border:1px solid #e2e8f0;border-left:4px solid {dot_c};border-radius:10px;
            padding:0.9rem 1.1rem 0.8rem 1rem;margin-bottom:0.75rem;background:white;
            box-shadow:0 1px 3px rgba(0,0,0,0.04),0 3px 8px rgba(0,0,0,0.04)">
  <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:0.7rem">
    <div style="color:{dot_c};font-size:0.67rem;font-weight:800;text-transform:uppercase;
                letter-spacing:0.09em;display:flex;align-items:center;gap:0.3rem">
      <span style="display:inline-block;width:14px;height:2px;background:{dot_c};border-radius:1px"></span>
      Paper {rank}
    </div>
    <span style="background:{dot_c};color:white;padding:3px 11px;border-radius:20px;
                 font-size:0.67rem;font-weight:700;letter-spacing:0.04em;flex-shrink:0">
      {label}&nbsp;·&nbsp;{_sim:.0%}
    </span>
  </div>
  <div class="f-label">Judul</div>
  <div class="f-box">{judul}</div>
  <div class="f-label">Abstrak</div>
  <div class="f-box f-box-lg">{abstrak_s}</div>
  <div class="f-label">Keyword</div>
  <div class="f-box">{kw}</div>
</div>""")

        st.markdown("".join(html_parts), unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    # ── Data Artikel (admin) ──────────────────────────────────────────────────
    st.markdown("<br>", unsafe_allow_html=True)
    with st.expander("Data Artikel", expanded=False):
        st.caption(f"Data saat ini: **{len(corpus)} artikel**")
        up = st.file_uploader("Ganti data artikel (CSV: Judul, ABSTRAK, Keyword)", type=["csv"])
        if up:
            try:
                nd = pd.read_csv(up)
                nd.to_csv(CSV_PATH, index=False)
                st.session_state["corpus"] = nd
                _load_csv.clear()
                st.success(f"✅ {len(nd)} artikel berhasil disimpan.")
                st.rerun()
            except Exception as exc:
                st.error(str(exc))

    # ── Tombol Kembali ────────────────────────────────────────────────────────
    st.markdown("<br>", unsafe_allow_html=True)
    _, col_btn, _ = st.columns([2, 1, 2])
    with col_btn:
        if st.button("← Kembali", key="btn_back", use_container_width=True):
            st.session_state["page"] = "input"
            st.rerun()
