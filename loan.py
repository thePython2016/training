import streamlit as st
import pickle as pkl
import pandas as pd

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Loan Approval Prediction",
    page_icon="🏦",
    layout="centered",
)

# ── Docker-Desktop-inspired CSS ───────────────────────────────────────────────
st.markdown("""
<style>
/* ── Google Font: DM Sans (clean, modern, similar to Docker's UI font) ── */
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@300;400;500;600;700&display=swap');

/* ── Root variables ── */
:root {
    --docker-blue:      #1D63ED;
    --docker-blue-dark: #1550C5;
    --docker-blue-light:#EEF3FD;
    --surface:          #FFFFFF;
    --surface-alt:      #F8F9FB;
    --border:           #E2E6EA;
    --border-dashed:    #BAC8DC;
    --text-primary:     #1A1F36;
    --text-secondary:   #6B7694;
    --text-muted:       #9BA5C0;
    --danger:           #E03131;
    --success:          #2F9E44;
    --badge-bg:         #E8F0FE;
    --badge-text:       #1D63ED;
    --shadow-card:      0 2px 12px rgba(0,0,0,0.08), 0 0 0 1px rgba(0,0,0,0.04);
    --shadow-btn:       0 2px 6px rgba(29,99,237,0.30);
    --radius-card:      12px;
    --radius-input:     8px;
    --radius-btn:       8px;
}

/* ── Global reset ── */
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif !important;
    color: var(--text-primary);
}

/* ── App background ── */
.stApp {
    background: #EDF0F5;
    min-height: 100vh;
}

/* ── Hide default Streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding-top: 2rem !important; }

/* ── Top title bar (mimics Docker's modal header) ── */
.docker-header {
    background: var(--surface);
    border-radius: var(--radius-card) var(--radius-card) 0 0;
    padding: 22px 28px 16px;
    border-bottom: 1px solid var(--border);
    display: flex;
    align-items: center;
    gap: 12px;
    box-shadow: var(--shadow-card);
    margin-bottom: 0;
}
.docker-title {
    font-size: 18px;
    font-weight: 700;
    color: var(--text-primary);
    letter-spacing: -0.3px;
    margin: 0;
}
.docker-badge {
    background: var(--badge-bg);
    color: var(--badge-text);
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 0.8px;
    text-transform: uppercase;
    padding: 2px 8px;
    border-radius: 20px;
    border: 1px solid rgba(29,99,237,0.2);
}
.docker-subtitle {
    font-size: 13px;
    color: var(--text-secondary);
    margin: 0;
}

/* ── Card body ── */
.docker-body {
    background: var(--surface);
    padding: 24px 28px 28px;
    border-radius: 0 0 var(--radius-card) var(--radius-card);
    box-shadow: var(--shadow-card);
    margin-bottom: 16px;
}

/* ── Dashed upload zone ── */
.upload-zone {
    border: 2px dashed var(--border-dashed);
    border-radius: var(--radius-card);
    background: var(--surface-alt);
    padding: 36px 24px;
    text-align: center;
    transition: border-color 0.2s, background 0.2s;
    margin-bottom: 20px;
}
.upload-zone:hover {
    border-color: var(--docker-blue);
    background: var(--docker-blue-light);
}
.upload-zone-icon {
    font-size: 36px;
    margin-bottom: 8px;
    display: block;
}
.upload-zone-title {
    font-size: 15px;
    font-weight: 600;
    color: var(--text-primary);
    margin-bottom: 4px;
}
.upload-zone-sub {
    font-size: 13px;
    color: var(--text-secondary);
}

/* ── Bottom taskbar (Docker's dark bottom bar) ── */
.docker-taskbar {
    background: #1C2232;
    border-radius: var(--radius-card);
    padding: 12px 20px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-top: 8px;
    box-shadow: 0 4px 16px rgba(0,0,0,0.20);
}
.taskbar-label {
    color: #A0AABD;
    font-size: 12.5px;
    font-weight: 500;
}
.taskbar-value {
    color: #E8ECF5;
    font-size: 12.5px;
    font-weight: 600;
}
.taskbar-link {
    color: #4D8EF5;
    font-size: 12.5px;
    text-decoration: none;
    font-weight: 500;
}

/* ── Tabs ── */
.stTabs [data-baseweb="tab-list"] {
    background: var(--surface);
    border-radius: var(--radius-card) var(--radius-card) 0 0;
    padding: 0 24px;
    border-bottom: 1px solid var(--border);
    box-shadow: 0 1px 4px rgba(0,0,0,0.05);
    gap: 0;
}
.stTabs [data-baseweb="tab"] {
    font-family: 'DM Sans', sans-serif !important;
    font-size: 13.5px !important;
    font-weight: 500 !important;
    color: var(--text-secondary) !important;
    padding: 14px 18px !important;
    border-bottom: 2px solid transparent !important;
    border-radius: 0 !important;
    background: transparent !important;
    transition: color 0.15s !important;
}
.stTabs [aria-selected="true"] {
    color: var(--docker-blue) !important;
    border-bottom-color: var(--docker-blue) !important;
    font-weight: 600 !important;
}
.stTabs [data-baseweb="tab-panel"] {
    background: var(--surface);
    border-radius: 0 0 var(--radius-card) var(--radius-card);
    padding: 28px !important;
    box-shadow: var(--shadow-card);
}

/* ── Form inputs ── */
.stTextInput > div > div > input,
.stNumberInput > div > div > input {
    font-family: 'DM Sans', sans-serif !important;
    font-size: 13.5px !important;
    border: 1px solid var(--border) !important;
    border-radius: var(--radius-input) !important;
    background: var(--surface-alt) !important;
    color: var(--text-primary) !important;
    padding: 10px 14px !important;
    transition: border-color 0.2s, box-shadow 0.2s !important;
}
.stTextInput > div > div > input:focus,
.stNumberInput > div > div > input:focus {
    border-color: var(--docker-blue) !important;
    box-shadow: 0 0 0 3px rgba(29,99,237,0.12) !important;
    outline: none !important;
    background: #fff !important;
}
.stTextInput > label,
.stNumberInput > label {
    font-family: 'DM Sans', sans-serif !important;
    font-size: 12.5px !important;
    font-weight: 600 !important;
    color: var(--text-secondary) !important;
    text-transform: uppercase !important;
    letter-spacing: 0.5px !important;
    margin-bottom: 4px !important;
}

/* ── Divider / section label ── */
.section-label {
    font-size: 11px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 1px;
    color: var(--text-muted);
    padding: 16px 0 8px;
    border-top: 1px solid var(--border);
    margin-top: 8px;
}

/* ── Primary button (Docker blue) ── */
.stButton > button {
    font-family: 'DM Sans', sans-serif !important;
    font-size: 14px !important;
    font-weight: 600 !important;
    background: var(--docker-blue) !important;
    color: #fff !important;
    border: none !important;
    border-radius: var(--radius-btn) !important;
    padding: 10px 28px !important;
    box-shadow: var(--shadow-btn) !important;
    transition: background 0.15s, box-shadow 0.15s, transform 0.1s !important;
    cursor: pointer !important;
    letter-spacing: 0.1px !important;
}
.stButton > button:hover {
    background: var(--docker-blue-dark) !important;
    box-shadow: 0 4px 12px rgba(29,99,237,0.38) !important;
    transform: translateY(-1px) !important;
}
.stButton > button:active {
    transform: translateY(0) !important;
}

/* ── Alerts ── */
.stAlert {
    border-radius: var(--radius-input) !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 13.5px !important;
    border: none !important;
}

/* ── File uploader ── */
[data-testid="stFileUploader"] {
    border: 2px dashed var(--border-dashed) !important;
    border-radius: var(--radius-card) !important;
    background: var(--surface-alt) !important;
    padding: 24px !important;
    transition: border-color 0.2s !important;
}
[data-testid="stFileUploader"]:hover {
    border-color: var(--docker-blue) !important;
    background: var(--docker-blue-light) !important;
}
[data-testid="stFileUploader"] label {
    font-family: 'DM Sans', sans-serif !important;
    color: var(--text-secondary) !important;
    font-size: 13.5px !important;
}

/* ── Dataframe ── */
.stDataFrame {
    border: 1px solid var(--border) !important;
    border-radius: var(--radius-input) !important;
    overflow: hidden !important;
}

/* ── Input row grid ── */
.input-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 0 24px;
}

/* ── Tooltip hint text ── */
.hint-text {
    font-size: 11.5px;
    color: var(--text-muted);
    margin-top: 2px;
    margin-bottom: 12px;
}
</style>
""", unsafe_allow_html=True)

# ── Load models ───────────────────────────────────────────────────────────────
@st.cache_resource
def load_models():
    model       = pkl.load(open("model.pkl", "rb"))
    transformer = pkl.load(open("Transformer_.pkl", "rb"))
    enc         = pkl.load(open("label.pkl", "rb"))
    return model, transformer, enc

try:
    model, Transformer, enc = load_models()
    models_loaded = True
except Exception:
    models_loaded = False

# ── Header card ───────────────────────────────────────────────────────────────
st.markdown("""
<div class="docker-header">
    <div>
        <div style="display:flex;align-items:center;gap:10px;margin-bottom:4px;">
            <p class="docker-title">🏦 Loan Approval Prediction</p>
            <span class="docker-badge">ML Model</span>
        </div>
        <p class="docker-subtitle">Submit applicant data to get an instant loan decision.</p>
    </div>
</div>
""", unsafe_allow_html=True)

if not models_loaded:
    st.warning("⚠️ Model files not found. Place `model.pkl`, `Transformer_.pkl`, and `enc.pkl` in the same directory.")

# ── Tabs ──────────────────────────────────────────────────────────────────────
tab1, tab2 = st.tabs(["📋  Manual Entry", "📂  Batch Upload"])

# ════════════════════════════════════════════════════════
# TAB 1 — Manual Form
# ════════════════════════════════════════════════════════
with tab1:
    st.markdown('<p class="section-label">Applicant Profile</p>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        numDepend    = st.number_input("No. of Dependents", min_value=0, step=1)
        edu          = st.selectbox("Education Level", ["Graduate", "Not Graduate"])
        emploStatus  = st.selectbox("Self Employed?", ["Yes", "No"])
    with col2:
        incomeAnnum  = st.number_input("Annual Income (₹)", min_value=0, step=10000)
        loanAmount   = st.number_input("Loan Amount (₹)", min_value=0, step=10000)

    st.markdown('<p class="section-label">Asset Details</p>', unsafe_allow_html=True)

    col3, col4 = st.columns(2)
    with col3:
        resValue  = st.number_input("Residential Asset Value (₹)", min_value=0, step=10000)
        commValue = st.number_input("Commercial Asset Value (₹)", min_value=0, step=10000)
    with col4:
        luxValue  = st.number_input("Luxury Asset Value (₹)", min_value=0, step=10000)
        bankVal   = st.number_input("Bank Asset Value (₹)", min_value=0, step=10000)

    st.markdown("<br>", unsafe_allow_html=True)
    predict_btn = st.button("Predict Loan Status", key="manual_predict")

    if predict_btn:
        errors = []
        if numDepend <= 0:      errors.append("Enter a valid number of dependents.")
        if incomeAnnum <= 0:   errors.append("Enter a valid annual income.")
        if loanAmount <= 0:    errors.append("Enter a valid loan amount.")
        if resValue <= 0:      errors.append("Enter a valid residential asset value.")
        if commValue <= 0:     errors.append("Enter a valid commercial asset value.")
        if luxValue <= 0:      errors.append("Enter a valid luxury asset value.")
        if bankVal <= 0:       errors.append("Enter a valid bank asset value.")

        for err in errors:
            st.error(f"⚠️ {err}")

        if not errors and models_loaded:
            data = pd.DataFrame({
                "noofdependents":         [numDepend],
                "education":              [edu],
                "selfemployed":           [emploStatus],
                "incomeannum":            [incomeAnnum],
                "loanamount":             [loanAmount],
                "residentialassetsvalue": [resValue],
                "commercialassetsvalue":  [commValue],
                "luxuryassetsvalue":      [luxValue],
                "bankassetvalue":         [bankVal],
            })
            data["education"]    = data["education"].map({"Graduate": 1, "Not Graduate": 0})
            data["selfemployed"] = data["selfemployed"].map({"Yes": 1, "No": 0})

            TransformData = Transformer.transform(data)
            prediction    = model.predict(TransformData)
            data["Prediction"] = prediction
            label         = enc.inverse_transform(prediction)[0]

            if "approved" in str(label).lower():
                st.success(f"✅ Result: **{label}**")
            else:
                st.error(f"❌ Result: **{label}**")

            st.dataframe(data, use_container_width=True)

# ════════════════════════════════════════════════════════
# TAB 2 — Batch Upload
# ════════════════════════════════════════════════════════
with tab2:
    st.markdown("""
    <div class="upload-zone">
        <span class="upload-zone-icon">📄</span>
        <p class="upload-zone-title">Select a CSV file to upload</p>
        <p class="upload-zone-sub">Batch-predict loan approvals for multiple applicants at once.</p>
    </div>
    """, unsafe_allow_html=True)

    file       = st.file_uploader("Browse files", type="csv", label_visibility="collapsed")
    upload_btn = st.button("Predict Loan Status", key="batch_predict")

    if upload_btn:
        if not file:
            st.error("⚠️ Please upload a CSV file before predicting.")
        elif not models_loaded:
            st.error("⚠️ Model files are missing. Cannot run predictions.")
        else:
            fileData = pd.read_csv(file)
            fileData.columns = fileData.columns.str.replace("_", "").str.strip()

            TransformFile = Transformer.transform(fileData)
            predictFile   = model.predict(TransformFile)
            fileData["Predicted"] = enc.inverse_transform(predictFile)

            st.success(f"✅ Predicted {len(fileData)} records successfully.")
            st.dataframe(fileData, use_container_width=True)

# ── Bottom taskbar ─────────────────────────────────────────────────────────────
st.markdown("""
<div class="docker-taskbar">
    <span class="taskbar-label">App &nbsp;·&nbsp; <span class="taskbar-value">Loan Application App</span></span>
    <span class="taskbar-label">Runtime &nbsp;·&nbsp; <span class="taskbar-value">cx0web</span></span>
    <span class="taskbar-label">Context &nbsp;·&nbsp; <span class="taskbar-value">default</span></span>
    <a class="taskbar-link" href="#">Learn more ↗</a>
</div>
""", unsafe_allow_html=True)