# 🛡️ AI Expense Auditor Agent

An enterprise-grade financial compliance tool that uses local LLMs (Ollama) to audit expense reports, identify policy violations, and generate professional PDF summaries.

## 🚀 Getting Started

### 1. Install Ollama
- **Download**: Visit [ollama.com](https://ollama.com) and download the version for Windows.
- **Install**: Run the installer and ensure Ollama is running in your system tray.
- **Download Model**: Open your terminal (PowerShell or Command Prompt) and run:
  ```powershell
  ollama run llama3.2
  ```
  *(This will download the Llama 3.2 model required for the audit).*

### 2. Install Python
- Ensure you have **Python 3.10 or higher** installed. You can download it from [python.org](https://www.python.org/).

### 3. Setup Project & Dependencies
1. Clone or open this project directory.
2. Open a terminal in the project folder and install the requirements:
   ```powershell
   pip install -r requirements.txt
   ```

### 4. Run the Program
1. Start the application by running:
   ```powershell
   python app.py
   ```
2. Open your browser to the URL shown in the terminal (usually `http://127.0.0.1:7860`).

---

## 📁 Project Structure
- `app.py`: The main dashboard (Gradio).
- `data/`: Folder containing the `sample_expenses.csv` (generated for testing).
- `reports/`: Folder where all generated PDF audit reports are saved.
- `src/`: Logic modules for LLM processing, data generation, and PDF creation.

## 📊 Audit Policy
The AI is configured to flag the following:
- **Meals**: Over ₹2,000.
- **Late Travel**: Uber/Taxi between 11:00 PM and 5:00 AM.
- **Documentation**: Missing descriptions for expenses > ₹50,000.
- **Personal**: Subscriptions or shopping (e.g., Netflix, Steam, Zara).

## 🛠️ Generating New Mock Data
If you want to generate a fresh dataset with 500 records:
```powershell
python src/data_gen.py
```
This will overwrite `data/sample_expenses.csv`.
