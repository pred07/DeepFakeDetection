# Deep Fake Analysis Engine 🛡️

Advanced Rule-Based Metadata Digital Forensic Suite. Detect AI manipulation and digital tampering by analyzing the file's hidden "DNA."

## 🚀 Key Features
- **Digital Forensic Analysis**: Scans for 50+ forensic markers.
- **Rule-Based Detection**: No black-box AI; provides clear, explainable reasons for every flag.
- **Risk Index 0-100**: Intuitive scoring with Likely Authentic, Suspicious, or Likely Deepfake verdicts.
- **Premium Dashboard**: Custom ultra-wide command center interface.
- **One-Click Export**: Professional PDF forensic reports.

---

## 🛠️ Installation (Local Setup)

### 1. Prerequisites
- **Python 3.9+**
- **FFmpeg** (Required for Video Analysis): 
    - **Windows**: `choco install ffmpeg`
    - **Mac**: `brew install ffmpeg`
    - **Linux**: `sudo apt install ffmpeg`

### 2. Setup
Clone or download this directory, then:
```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run the application
python -m streamlit run app.py
```

---

## 🔬 How to Use
1. **Launch**: Run the command above and open the local URL in your browser.
2. **Upload**: Drag & drop any image (JPG, PNG) or video (MP4, AVI, MOV).
3. **Analyze**: The engine will automatically scan the file layers.
4. **Review**: Check the **Risk Index** and the **Forensic Findings Breakdown**.
5. **Export**: Click **"⚖️ Export PDF"** to get a formal analysis report.

---

## 📂 Project Structure
- `app.py`: The Main Dashboard (UI).
- `src/`: Core forensic services (Extractor, Analyzer, Scoring, Reporting).
- `DOCUMENTATION.md`: For a deep dive into the methodology and code structure.

---

## ⚖️ Disclaimer
This tool identifies digital tampering through metadata analysis. While very effective against most generators and editors, metadata can be forged or stripped. This tool should be used as part of a wider forensic process.
