# 🚀 FinGuard – AI-Powered Fraud Detection for Securities Markets

FinGuard is an AI-driven fraud prevention system designed for securities markets.  
It detects unusual trading patterns in real-time, assigns risk scores, and generates fraud reports.

---

## 🔑 Features
- ✅ Detects anomalies in trade data using **Isolation Forest (AI/ML)**
- ✅ Assigns **fraud risk scores** (0–100)
- ✅ Exports fraud report as **CSV**
- ✅ Saves fraud detection **plot (PNG)**
- ✅ Scalable and adaptable to real-world securities data

---

## 🏗️ System Architecture
```mermaid
flowchart TD
    A[Trade Data Stream] --> B[Data Preprocessing]
    B --> C[AI/ML Model: Isolation Forest]
    C --> D{Fraud Detected?}
    D -- Yes --> E[Generate Fraud Report CSV]
    D -- Yes --> F[Save Fraud Plot PNG]
    D -- No --> G[Mark as Normal Trade]
```

---

📊 **Sample Output**

- `fraudulent_trades.csv` → list of detected fraud cases  
- `fraud_plot.png` → scatter plot (red = fraud, blue = normal)

---

⚙️ **Tech Stack**  
- Python  
- AI/ML: Scikit-learn (Isolation Forest)  
- Data: Pandas, NumPy  
- Visualization: Matplotlib  

---

🚀 **Run Locally**

```bash
# Clone repo
git clone https://github.com/your-username/FinGuard.git
cd FinGuard

# Install dependencies
pip install -r requirements.txt

# Run fraud detection
python fraud_detection.py
```

---

📈 **Potential Impact**  

FinGuard helps securities regulators, stock exchanges, and investors by:
- Enhancing investor protection  
- Increasing market transparency  
- Reducing fraudulent transactions  
- Supporting real-time surveillance  

---


