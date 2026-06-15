import streamlit as st

st.set_page_config(
    page_title="Calculateur TRS",
    page_icon="⚙️",
    layout="wide"
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600&family=DM+Mono&display=swap');

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }

    .main { background-color: #f7f6f3; }

    .block-container {
        padding: 2rem 3rem;
        max-width: 1100px;
    }

    .app-title {
        font-size: 28px;
        font-weight: 600;
        color: #1a1a18;
        margin-bottom: 4px;
    }
    .app-sub {
        font-size: 18px;
        color: #4A7C59;
        font-weight: 500;
        margin-bottom: 2rem;
        letter-spacing: 0.02em;
    }

    .section-label {
        font-size: 14px;
        font-weight: 700;
        letter-spacing: 0.08em;
        color: #1a1a18;
        text-transform: uppercase;
        margin-bottom: 12px;
        margin-top: 8px;
    }

    /* TRS Hero */
    .trs-hero {
        background: #ffffff;
        border: 1px solid #e5e3da;
        border-radius: 16px;
        padding: 36px 24px;
        text-align: center;
        margin-bottom: 1.5rem;
    }
    .trs-number {
        font-size: 64px;
        font-weight: 600;
        line-height: 1;
        margin-bottom: 6px;
    }
    .trs-subtitle {
        font-size: 14px;
        color: #888780;
    }
    .trs-badge {
        display: inline-block;
        margin-top: 10px;
        padding: 4px 14px;
        border-radius: 99px;
        font-size: 12px;
        font-weight: 500;
    }

    /* Indicator Cards */
    .indicator-card {
        border-radius: 14px;
        padding: 20px 20px 16px;
        text-align: center;
    }
    .ind-label {
        font-size: 11px;
        font-weight: 600;
        letter-spacing: 0.06em;
        text-transform: uppercase;
        margin-bottom: 6px;
    }
    .ind-value {
        font-size: 36px;
        font-weight: 600;
        line-height: 1;
        margin-bottom: 10px;
    }
    .progress-bar-bg {
        background: rgba(0,0,0,0.08);
        border-radius: 99px;
        height: 7px;
        overflow: hidden;
        margin-bottom: 8px;
    }
    .progress-bar-fill {
        height: 100%;
        border-radius: 99px;
        transition: width 0.4s ease;
    }
    .ind-formula {
        font-size: 11px;
        opacity: 0.65;
        font-family: 'DM Mono', monospace;
    }

    /* Summary card */
    .summary-card {
        background: #ffffff;
        border: 1px solid #e5e3da;
        border-radius: 14px;
        padding: 18px 20px;
    }
    .summary-row {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 7px 0;
        border-bottom: 0.5px solid #e5e3da;
        font-size: 16px;
    }
    .summary-row:last-child { border-bottom: none; }
    .summary-key { color: #555; font-weight: 500; }
    .summary-val { font-weight: 700; color: #1a1a18; font-size: 17px; }

    /* Streamlit number inputs */
    div[data-testid="stNumberInput"] > label {
        font-size: 15px !important;
        color: #333 !important;
        font-weight: 700 !important;
    }
    div[data-testid="stNumberInput"] input {
        font-size: 20px !important;
        font-weight: 700 !important;
        color: #1a1a18 !important;
    }

    /* Divider */
    hr { border-color: #e5e3da; margin: 1.5rem 0; }

    .tip {
        font-size: 14px;
        font-weight: 700;
        color: #1a1a18;
        font-style: italic;
        margin-top: 8px;
    }
</style>
""", unsafe_allow_html=True)


def get_trs_color(val):
    """TRS : Excellent >= 70% | A ameliorer < 70%"""
    if val >= 70:
        return {"hex": "#3B6D11", "bg": "#EAF3DE", "label": "Excellent"}
    else:
        return {"hex": "#A32D2D", "bg": "#FCEBEB", "label": "A ameliorer"}

def get_indicator_color(val, indicator):
    """Disponibilite/Performance : seuil 85% | Qualite : seuil 90%"""
    seuil = 90 if indicator == "qualite" else 85
    if val >= seuil:
        return {"hex": "#3B6D11", "bg": "#EAF3DE", "bar": "#639922", "label": "Excellent"}
    else:
        return {"hex": "#A32D2D", "bg": "#FCEBEB", "bar": "#C0392B", "label": "A ameliorer"}


def progress_bar(pct_val, color_hex):
    width = min(100, max(0, pct_val))
    return f"""
    <div class="progress-bar-bg">
      <div class="progress-bar-fill" style="width:{width:.1f}%; background:{color_hex};"></div>
    </div>
    """


# ── Header ──────────────────────────────────────────────────────────────────
st.markdown('<div class="app-title">⚙️ Calculateur TRS</div>', unsafe_allow_html=True)
st.markdown('<div class="app-sub">Taux de Rendement Synthétique · Disponibilité · Performance · Qualité</div>', unsafe_allow_html=True)

# ── Inputs ───────────────────────────────────────────────────────────────────
st.markdown('<div class="section-label">Données de production</div>', unsafe_allow_html=True)

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    to = st.number_input("Temps d'ouverture (min)", min_value=0.0, value=480.0, step=1.0)
with col2:
    arrets = st.number_input("Arrêts non planifiés (min)", min_value=0.0, value=60.0, step=1.0)
with col3:
    cadence = st.number_input("Cadence théorique (kg/h)", min_value=0.1, value=25.0, step=0.5)
with col4:
    produites = st.number_input("Masse produite (kg)", min_value=0.0, value=150.0, step=0.5)
with col5:
    conformes = st.number_input("Masse conforme (kg)", min_value=0.0, value=140.0, step=0.5)

st.markdown("---")

# ── Calculs ──────────────────────────────────────────────────────────────────
tr = max(0.0, to - arrets)
tr_h = tr / 60.0

D = (tr / to) if to > 0 else 0.0
P = (produites / (cadence * tr_h)) if (tr_h > 0 and cadence > 0) else 0.0
Q = (conformes / produites) if produites > 0 else 0.0
TRS = D * P * Q

D_pct = D * 100
P_pct = P * 100
Q_pct = Q * 100
TRS_pct = TRS * 100

trs_meta = get_trs_color(TRS_pct)
dispo_meta = get_indicator_color(D_pct, "disponibilite")
perf_meta  = get_indicator_color(P_pct, "performance")
qual_meta  = get_indicator_color(Q_pct, "qualite")
theor = cadence * (to / 60)
rebuts = produites - conformes

# ── TRS Hero ─────────────────────────────────────────────────────────────────
st.markdown(f"""
<div class="trs-hero">
  <div class="trs-number" style="color:{trs_meta['hex']};">{TRS_pct:.1f}%</div>
  <div class="trs-subtitle">Taux de Rendement Synthétique (TRS)</div>
  <div><span class="trs-badge" style="background:{trs_meta['bg']};color:{trs_meta['hex']};">{trs_meta['label']}</span></div>
</div>
""", unsafe_allow_html=True)

# ── Indicateurs ───────────────────────────────────────────────────────────────
st.markdown('<div class="section-label">Indicateurs détaillés</div>', unsafe_allow_html=True)

ci1, ci2, ci3 = st.columns(3)

with ci1:
    st.markdown(f"""
    <div class="indicator-card" style="background:{dispo_meta['bg']}; border:1px solid {dispo_meta['hex']}40;">
      <div class="ind-label" style="color:{dispo_meta['hex']};">Disponibilité</div>
      <div class="ind-value" style="color:{dispo_meta['hex']};">{D_pct:.1f}%</div>
      {progress_bar(D_pct, dispo_meta['bar'])}
      <span class="trs-badge" style="background:{dispo_meta['bg']};color:{dispo_meta['hex']};border:1px solid {dispo_meta['hex']}60;">{dispo_meta['label']}</span>
      <div class="ind-formula" style="color:{dispo_meta['hex']};margin-top:8px;">( TO − Arrêts ) / TO · seuil 85%</div>
    </div>
    """, unsafe_allow_html=True)

with ci2:
    st.markdown(f"""
    <div class="indicator-card" style="background:{perf_meta['bg']}; border:1px solid {perf_meta['hex']}40;">
      <div class="ind-label" style="color:{perf_meta['hex']};">Performance</div>
      <div class="ind-value" style="color:{perf_meta['hex']};">{P_pct:.1f}%</div>
      {progress_bar(P_pct, perf_meta['bar'])}
      <span class="trs-badge" style="background:{perf_meta['bg']};color:{perf_meta['hex']};border:1px solid {perf_meta['hex']}60;">{perf_meta['label']}</span>
      <div class="ind-formula" style="color:{perf_meta['hex']};margin-top:8px;">kg produits / ( TR × Cadence ) · seuil 85%</div>
    </div>
    """, unsafe_allow_html=True)

with ci3:
    st.markdown(f"""
    <div class="indicator-card" style="background:{qual_meta['bg']}; border:1px solid {qual_meta['hex']}40;">
      <div class="ind-label" style="color:{qual_meta['hex']};">Qualité</div>
      <div class="ind-value" style="color:{qual_meta['hex']};">{Q_pct:.1f}%</div>
      {progress_bar(Q_pct, qual_meta['bar'])}
      <span class="trs-badge" style="background:{qual_meta['bg']};color:{qual_meta['hex']};border:1px solid {qual_meta['hex']}60;">{qual_meta['label']}</span>
      <div class="ind-formula" style="color:{qual_meta['hex']};margin-top:8px;">kg conformes / kg produits · seuil 90%</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# ── Récapitulatif ─────────────────────────────────────────────────────────────
st.markdown('<div class="section-label">Récapitulatif</div>', unsafe_allow_html=True)

st.markdown(f"""
<div class="summary-card">
  <div class="summary-row"><span class="summary-key">Temps d'ouverture (TO)</span><span class="summary-val">{to:.0f} min</span></div>
  <div class="summary-row"><span class="summary-key">Temps de run effectif (TR)</span><span class="summary-val">{tr:.0f} min</span></div>
  <div class="summary-row"><span class="summary-key">Production théorique maximum</span><span class="summary-val">{theor:.1f} kg</span></div>
  <div class="summary-row"><span class="summary-key">Masse produite</span><span class="summary-val">{produites:.1f} kg</span></div>
  <div class="summary-row"><span class="summary-key">Masse conforme</span><span class="summary-val">{conformes:.1f} kg</span></div>
  <div class="summary-row"><span class="summary-key">Masse rebutée</span><span class="summary-val">{rebuts:.1f} kg</span></div>
  <div class="summary-row">
    <span class="summary-key" style="font-weight:500;color:#1a1a18;">TRS = Dispo × Perf × Qualité</span>
    <span class="summary-val" style="color:{trs_meta['hex']};font-size:15px;">
      {D_pct:.1f}% × {P_pct:.1f}% × {Q_pct:.1f}% = {TRS_pct:.1f}%
    </span>
  </div>
</div>
""", unsafe_allow_html=True)

st.markdown('<p class="tip">* La cadence théorique est exprimée en kg/heure. Les temps sont en minutes. Les quantités sont en kilogrammes (kg).</p>', unsafe_allow_html=True)
