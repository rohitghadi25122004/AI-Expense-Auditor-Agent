import gradio as gr
import pandas as pd
import os
import time
from datetime import datetime
from src.llm_engine import LLMEngine
from src.pdf_maker import PDFMaker

# Initialize logic modules
engine = LLMEngine()
pdf_maker = PDFMaker()

# PREMIUM MODERN UI STYLING
custom_css = """
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&display=swap');

:root {
    --primary: #6366f1;
    --primary-hover: #4f46e5;
    --bg-dark: #0f172a;
    --bg-card: rgba(30, 41, 59, 0.7);
    --text-white: #f8fafc;
    --text-muted: #94a3b8;
    --accent: #38bdf8;
    --success: #10b981;
}

body, .gradio-container {
    background: radial-gradient(circle at top left, #1e1b4b, #0f172a) !important;
    font-family: 'Outfit', sans-serif !important;
    color: var(--text-white) !important;
}

/* Glassmorphism Sidebar/Navbar */
.navbar {
    background: rgba(15, 23, 42, 0.8) !important;
    backdrop-filter: blur(12px) !important;
    border-bottom: 1px solid rgba(255, 255, 255, 0.1) !important;
    padding: 1rem 2rem !important;
    position: sticky !important;
    top: 0;
    z-index: 100;
}

.nav-btn {
    background: transparent !important;
    border: none !important;
    color: var(--text-muted) !important;
    font-weight: 600 !important;
    font-size: 1rem !important;
    padding: 0.75rem 1.5rem !important;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
    cursor: pointer !important;
    border-radius: 8px !important;
}

.nav-btn:hover {
    color: var(--text-white) !important;
    background: rgba(255, 255, 255, 0.05) !important;
}

.nav-btn.active {
    color: var(--primary) !important;
    background: rgba(99, 102, 241, 0.1) !important;
    box-shadow: inset 0 0 0 1px rgba(99, 102, 241, 0.2) !important;
}

/* Main Content Area */
.content-wrapper {
    max-width: 1200px !important;
    margin: 3rem auto !important;
    padding: 0 2rem !important;
    animation: fadeIn 0.6s ease-out;
}

@keyframes fadeIn {
    from { opacity: 0; transform: translateY(10px); }
    to { opacity: 1; transform: translateY(0); }
}

/* Cards */
.glass-card {
    background: var(--bg-card) !important;
    backdrop-filter: blur(16px) !important;
    border: 1px solid rgba(255, 255, 255, 0.1) !important;
    border-radius: 24px !important;
    padding: 2.5rem !important;
    box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.5) !important;
}

/* Header */
.app-header {
    text-align: center;
    margin-bottom: 3rem;
}

.app-header h1 {
    font-size: 3.5rem !important;
    font-weight: 800 !important;
    background: linear-gradient(to right, #818cf8, #38bdf8);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 0.5rem !important;
}

.app-header p {
    color: var(--text-muted);
    font-size: 1.25rem;
}

/* Upload Area */
.upload-zone {
    border: 2px dashed rgba(255, 255, 255, 0.1) !important;
    border-radius: 20px !important;
    transition: all 0.3s ease !important;
    background: rgba(255, 255, 255, 0.02) !important;
}

.upload-zone:hover {
    border-color: var(--primary) !important;
    background: rgba(99, 102, 241, 0.05) !important;
}

/* Custom Buttons */
.primary-btn {
    background: linear-gradient(135deg, var(--primary), var(--primary-hover)) !important;
    color: white !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 1rem 2rem !important;
    font-weight: 700 !important;
    font-size: 1.1rem !important;
    transition: all 0.3s transform ease !important;
    box-shadow: 0 10px 15px -3px rgba(99, 102, 241, 0.4) !important;
}

.primary-btn:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 20px 25px -5px rgba(99, 102, 241, 0.5) !important;
}

/* Hide Gradio Defaults */
footer { display: none !important; }
.gr-button-secondary { background: rgba(255, 255, 255, 0.05) !important; border: 1px solid rgba(255, 255, 255, 0.1) !important; }
"""

def process_upload(file):
    if file is None:
        return None, "Awaiting document upload...", gr.update(visible=False)
    df = pd.read_csv(file.name)
    return df.head(15), f"✅ **{len(df)} records detected.** Integrity check ready.", gr.update(visible=True)

def run_audit_flow(file):
    if file is None:
        return "Error: No file found.", None, gr.update(visible=False)
    
    df = pd.read_csv(file.name)
    csv_string = df.to_string(index=False)
    
    # AI Scan
    audit_summary = engine.analyze_expenses(csv_string)
    
    # PDF Generation
    pdf_path = pdf_maker.create_report(audit_summary)
    
    status_html = """
    <div style="padding:1.5rem; border-radius:16px; background:rgba(16, 185, 129, 0.1); border:1px solid rgba(16, 185, 129, 0.3); color:#34d399; font-weight:700; text-align:center;">
        <span style="font-size:1.5rem; margin-bottom:0.5rem; display:block;">✨ Audit Analysis Complete</span>
        Compliance report is ready for download.
    </div>
    """
    
    return audit_summary, pdf_path, status_html

with gr.Blocks(title="AI Expense Auditor") as demo:
    
    # --- NAVIGATION BAR ---
    with gr.Row(elem_classes="navbar"):
        with gr.Column(scale=1):
            gr.Markdown("### 💎 **AI EXPENSE AUDITOR**")
        with gr.Column(scale=4):
            with gr.Row():
                nav_home = gr.Button("🏠 Home", elem_classes=["nav-btn", "active"])
                nav_preview = gr.Button("🔍 Data Preview", elem_classes="nav-btn")
                nav_audit = gr.Button("🧠 Audit Center", elem_classes="nav-btn")
        with gr.Column(scale=1):
            gr.Markdown("<div style='text-align:right;'><span style='color:#38bdf8; font-size:0.8rem;'>System: Stable v2.0</span></div>")

    # --- MAIN CONTENT ---
    with gr.Column(elem_classes="content-wrapper"):
        
        # 1. HOME / UPLOAD PAGE
        with gr.Column(visible=True) as page_home:
            gr.HTML("""
                <div class="app-header">
                    <h1>Expense Auditor AI</h1>
                    <p>Financial compliance and anomaly detection via Llama 3.2 Intelligence</p>
                </div>
            """)
            
            with gr.Group(elem_classes="glass-card"):
                gr.Markdown("### 📂 Upload Financial Records\nSelect your CSV file to begin the AI-powered audit process.")
                file_input = gr.File(
                    label="", 
                    file_types=[".csv"], 
                    elem_classes="upload-zone"
                )
                upload_status = gr.Markdown("Awaiting document upload...")
                start_audit_btn = gr.Button("🚀 Initialize Audit Scan", variant="primary", elem_classes="primary-btn", visible=False)

        # 2. DATA PREVIEW PAGE
        with gr.Column(visible=False) as page_preview:
            gr.Markdown("## 📊 Transaction Intelligence Preview")
            with gr.Group(elem_classes="glass-card"):
                df_preview = gr.DataFrame(
                    interactive=False,
                    datatype="markdown",
                    wrap=True
                )

        # 3. AUDIT FINDINGS PAGE
        with gr.Column(visible=False) as page_audit:
            gr.Markdown("## 🧠 AI Audit Findings & Recommendations")
            with gr.Row():
                with gr.Column(scale=2):
                    with gr.Group(elem_classes="glass-card"):
                        gr.Markdown("### 📝 Detailed Auditor Observations")
                        status_indicator = gr.HTML("")
                        audit_output = gr.Textbox(
                            label="", 
                            lines=20,
                            placeholder="Awaiting scan completion..."
                        )
                
                with gr.Column(scale=1):
                    with gr.Group(elem_classes="glass-card"):
                        gr.Markdown("### 📄 Export Report")
                        pdf_output = gr.File(label="Download PDF Report")
                        gr.Markdown("""
                        ---
                        **Audit Metrics:**
                        - **Engine:** Llama 3.2
                        - **Protocol:** Strict Financial Compliance
                        - **Accuracy:** High Density Scan
                        """)

    # --- NAVIGATION LOGIC ---
    def navigate(target):
        # Update visibility of pages
        # Update styling of buttons (Gradio doesn't support direct CSS class update easily via output, 
        # but we can return multiple gr.update calls)
        updates = {
            page_home: gr.update(visible=(target == "home")),
            page_preview: gr.update(visible=(target == "preview")),
            page_audit: gr.update(visible=(target == "audit")),
            nav_home: gr.update(elem_classes=["nav-btn", "active"] if target == "home" else "nav-btn"),
            nav_preview: gr.update(elem_classes=["nav-btn", "active"] if target == "preview" else "nav-btn"),
            nav_audit: gr.update(elem_classes=["nav-btn", "active"] if target == "audit" else "nav-btn"),
        }
        return list(updates.values())

    nav_home.click(fn=lambda: navigate("home"), inputs=None, outputs=[page_home, page_preview, page_audit, nav_home, nav_preview, nav_audit])
    nav_preview.click(fn=lambda: navigate("preview"), inputs=None, outputs=[page_home, page_preview, page_audit, nav_home, nav_preview, nav_audit])
    nav_audit.click(fn=lambda: navigate("audit"), inputs=None, outputs=[page_home, page_preview, page_audit, nav_home, nav_preview, nav_audit])

    # --- FUNCTIONAL LOGIC ---
    file_input.change(
        fn=process_upload,
        inputs=file_input,
        outputs=[df_preview, upload_status, start_audit_btn]
    )
    
    start_audit_btn.click(
        fn=lambda: (
            gr.update(visible=False), # Hide home
            gr.update(visible=False), # Hide preview
            gr.update(visible=True),  # Show audit
            gr.update(elem_classes="nav-btn"), # Deactivate home
            gr.update(elem_classes=["nav-btn", "active"]), # Activate audit
            '<div style="padding:1.5rem; border-radius:16px; background:rgba(99, 102, 241, 0.1); border:1px solid rgba(99, 102, 241, 0.3); color:#818cf8; font-weight:700; text-align:center;">⌛ AI AGENT IS ANALYZING TRANSACTIONS...</div>'
        ),
        outputs=[page_home, page_preview, page_audit, nav_home, nav_audit, status_indicator]
    ).then(
        fn=run_audit_flow,
        inputs=file_input,
        outputs=[audit_output, pdf_output, status_indicator]
    )

if __name__ == "__main__":
    demo.launch(css=custom_css)