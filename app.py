import streamlit as st
import streamlit.components.v1 as components
import pandas as pd
import time
from report_generator import generate_report

st.set_page_config(page_title="Smart Report Generator", layout="wide")

# --------------------------------------------------
# ANIMATED HEADER
# --------------------------------------------------
components.html("""
<style>
@keyframes floatIn {
  0% { opacity: 0; transform: translateY(30px); }
  100% { opacity: 1; transform: translateY(0); }
}

@keyframes glow {
  0% { text-shadow: 0 0 5px #6366f1; }
  50% { text-shadow: 0 0 20px #6366f1; }
  100% { text-shadow: 0 0 5px #6366f1; }
}

.title span {
  display: inline-block;
  font-size: 48px;
  font-weight: 800;
  color: white;
  animation: floatIn 0.6s ease forwards, glow 2.5s infinite;
  opacity: 0;
}

.subtitle {
  text-align: center;
  color: #cbd5e1;
  font-size: 18px;
  margin-top: 10px;
}
</style>

<div style="text-align:center; margin-top:20px;">
  <div class="title">
    <span style="animation-delay:0s">📊</span>
    <span style="animation-delay:.05s"> </span>
    <span style="animation-delay:.1s">S</span>
    <span style="animation-delay:.15s">m</span>
    <span style="animation-delay:.2s">a</span>
    <span style="animation-delay:.25s">r</span>
    <span style="animation-delay:.3s">t</span>
    <span style="animation-delay:.35s"> </span>
    <span style="animation-delay:.4s">R</span>
    <span style="animation-delay:.45s">e</span>
    <span style="animation-delay:.5s">p</span>
    <span style="animation-delay:.55s">o</span>
    <span style="animation-delay:.6s">r</span>
    <span style="animation-delay:.65s">t</span>
    <span style="animation-delay:.7s"> </span>
    <span style="animation-delay:.75s">G</span>
    <span style="animation-delay:.8s">e</span>
    <span style="animation-delay:.85s">n</span>
    <span style="animation-delay:.9s">e</span>
    <span style="animation-delay:.95s">r</span>
    <span style="animation-delay:1s">a</span>
    <span style="animation-delay:1.05s">t</span>
    <span style="animation-delay:1.1s">o</span>
    <span style="animation-delay:1.15s">r</span>
  </div>

  <div class="subtitle">
    Upload Excel → Animated Insights → PDF Report
  </div>
</div>
""", height=180)

# --------------------------------------------------
# FILE UPLOAD
# --------------------------------------------------
uploaded_file = st.file_uploader("📁 Upload Excel File", type=["xlsx"])

if uploaded_file:
    df = pd.read_excel(uploaded_file)

    total_rows = len(df)
    total_cols = df.shape[1]
    total_sum = int(df.select_dtypes(include="number").sum().sum())
    avg_val = int(df.select_dtypes(include="number").mean().mean())

    # KPI CARDS
    components.html(f"""
    <style>
    .container {{
        display: flex;
        gap: 20px;
        justify-content: space-around;
        margin-top: 20px;
    }}
    .card {{
        background: linear-gradient(135deg, #1e293b, #0f172a);
        padding: 25px;
        border-radius: 18px;
        color: white;
        width: 220px;
        text-align: center;
        animation: slide 0.8s ease forwards;
        opacity: 0;
    }}
    @keyframes slide {{
        from {{ transform: translateY(30px); opacity: 0; }}
        to {{ transform: translateY(0); opacity: 1; }}
    }}
    </style>

    <div class="container">
        <div class="card"><h4>📄 Rows</h4><h2 id="v1">0</h2></div>
        <div class="card"><h4>📊 Columns</h4><h2 id="v2">0</h2></div>
        <div class="card"><h4>💰 Total</h4><h2 id="v3">0</h2></div>
        <div class="card"><h4>📉 Average</h4><h2 id="v4">0</h2></div>
    </div>

    <script>
    function animate(id, end) {{
        let v = 0;
        let step = Math.max(1, Math.floor(end / 40));
        let el = document.getElementById(id);
        let interval = setInterval(() => {{
            v += step;
            if (v >= end) {{
                v = end;
                clearInterval(interval);
            }}
            el.innerText = v;
        }}, 25);
    }}

    animate("v1", {total_rows});
    animate("v2", {total_cols});
    animate("v3", {total_sum});
    animate("v4", {avg_val});
    </script>
    """, height=280)

    # AI INSIGHTS
    st.markdown("## 🤖 AI Insights")

    numeric_cols = df.select_dtypes(include="number")

    for col in numeric_cols.columns:
        first = numeric_cols[col][:len(df)//2].mean()
        second = numeric_cols[col][len(df)//2:].mean()

        if first == 0:
            continue

        diff = ((second - first) / abs(first)) * 100

        if diff > 5:
            msg = f"📈 {col} increased by {round(diff,1)}%"
        elif diff < -5:
            msg = f"📉 {col} decreased by {abs(round(diff,1))}%"
        else:
            msg = f"➖ {col} remained stable"

        st.markdown(
            f"<div style='padding:12px;background:#1f2933;color:white;border-radius:10px;margin-bottom:8px;'>{msg}</div>",
            unsafe_allow_html=True
        )

    # PDF GENERATION
    if st.button("🚀 Generate PDF Report"):
        with st.spinner("Generating report..."):
            time.sleep(1)
            generate_report(uploaded_file, "report.pdf")

        st.success("✅ Report Generated!")
        with open("report.pdf", "rb") as f:
            st.download_button("📥 Download PDF", f, file_name="report.pdf")
