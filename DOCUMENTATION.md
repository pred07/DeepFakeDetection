# Deep Fake Analysis Engine: Comprehensive Technical Deep-Dive

## 🏗️ 1. Architectural System Diagram
The following Mermaid diagram illustrates the data flow from file upload to the final forensic report generation.

```mermaid
graph TD
    A[User Uploads File] --> B{app.py: UI Controller}
    B -->|Save Binary| C[Temp Storage]
    C --> D[src/extractor.py: Metadata Extractor]
    
    subgraph "Forensic Engine"
        D -->|Binary Tags| E[src/analyzer.py: Inconsistency Analyzer]
        E -->|Findings List| F[src/scoring.py: Scoring Engine]
        F -->|Risk Score + Verdict| G[Final Results Object]
    end
    
    G --> H[app.py: Plotly Visualizations]
    G --> I[src/reporting.py: PDF Report Gen]
    H --> J[User Dashboard View]
    I --> K[Downloadable Forensic PDF]
```

---

## 🛠️ 2. Technology Stack & Libraries

| Component | Technology | Purpose |
| :--- | :--- | :--- |
| **Framework** | Streamlit | Rapid UI development for data science and tools. |
| **Data Engine** | Pandas | Handling tabular metadata and finding structures. |
| **Visualization** | Plotly | Interactive Gauges and Severity Charts. |
| **Forensics** | ExifRead | RAW metadata extraction from binary headers. |
| **Forensics** | Pillow (PIL) | Image property analysis (Dimension, Mode, Format). |
| **Forensics** | FFmpeg-python | Wrapper for FFprobe to analyze video streams. |
| **Reporting** | ReportLab | Programmatic PDF generation for legal-ready reports. |
| **Styling** | Vanilla CSS | Custom "Whitelabel" premium theme injection. |

---

## 📂 3. Core Application: `app.py`
**Purpose:** The central command hub. It handles the UI state and orchestrates the forensic pipeline.
- **Premium Styling:** Custom CSS hides the standard Streamlit header/footer/deploy buttons.
- **State Selection:** Uses `initial_sidebar_state="collapsed"` for an ultra-wide layout.
- **Forensic Orchestration:** Uses `tempfile` to securely store the binary, then synchronously calls the Extractor -> Analyzer -> Scoring pipeline.

---

## 🧪 4. Metadata Extractor: `src/extractor.py`
**Purpose:** Pulls raw binary data from both images and videos.
- **`extract_image_metadata()`**: Uses `ExifRead` to bypass standard OS drivers and read hidden tags (GPS, Lens, DateTimeOriginal).
- **`extract_video_metadata()`**: Uses `FFprobe` to analyze codec levels and stream bitrates.

---

## 🧠 5. Forensic Rules Analyzer: `src/analyzer.py`
**Purpose:** Expert system containing the "Knowledge Base" of manipulation signals.
- **Red Flag DB:** Curated list of 20+ software signatures (e.g., `ffmpeg`, `remini`, `handbrake`).
- **Identity Check:** Flags files missing any "Make/Model" info.
- **Synthetic Duration:** Detects if the video duration is a perfect integer (e.g., `5.000s`), common in computer renders.

---

## 📈 6. Multi-Weighted Scoring: `src/scoring.py`
**Purpose:** Converts forensic flags into a unified risk score.
- **Weighting Matrix:**
    - **HIGH (40 pts):** Direct signatures of AI/Editing.
    - **MEDIUM (20 pts):** Structural anomalies (Time conflicts).
    - **LOW (10 pts):** Heuristic flags (Low metadata density).
- **Verdict Mapping:** 0-30 Authentic | 31-60 Suspicious | 61-100 Deepfake.

---

## 📑 7. Forensic Reporting: `src/reporting.py`
**Purpose:** Generates a professional PDF documentation of the forensic process.
- **ReportLab Engine:** Uses a `SimpleDocTemplate` to build the PDF.
- **Color Coding:** The "Verdict" section is dynamically colored to match the dashboard visuals.

---

## 🛡️ Summary for Presentations
- **Explainability**: Unlike AI, we show the exact binary tag that triggered the alert.
- **Speed**: Near-instantaneous check of the file's digital DNA.
- **Privacy**: Zero-cloud dependency; all analysis happens locally.
