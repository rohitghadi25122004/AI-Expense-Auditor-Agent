from langchain_ollama import OllamaLLM

class LLMEngine:
    def __init__(self, model_name="llama3.2"):
        self.llm = OllamaLLM(model=model_name)

    def analyze_expenses(self, csv_data_string):
        prompt = f"""
        You are an Elite Financial Compliance Auditor. Your task is to audit the following expense data and produce a high-impact, professional Audit Report.
        
        STRICT COMPLIANCE POLICIES:
        1. [CRITICAL] Meals > 2000 INR: Flag as 'High Meal Expense'.
        2. [WARNING] Late Night Travel (11 PM - 5 AM): Flag as 'Unusual Hour Travel'.
        3. [CRITICAL] Amount > 50,000 INR AND Blank Description: Flag as 'Missing Critical Documentation'.
        4. [PROHIBITED] Personal Merchants (Netflix, Steam, Zara, PlayStation, etc.): Flag as 'Direct Policy Violation'.
        5. [CHECK] Project Code Mismatch: Flag if expenses for 'CORP-GEN' are high-value (>10,000 INR).
        
        REPORT FORMAT (Detailed yet Concise):
        ---
        1. EXECUTIVE INSIGHTS (Bullet points)
           - Total Audit Surface (Records/Amount)
           - Risk Score (0-100)
           - Primary Risk Area (e.g., Personal Spend)
        
        2. ANOMALY LOG (Markdown Table)
           | ID | Risk Category | Employee | Amount | Severity | Brief Reason |
           |---|---|---|---|---|---|
        
        3. STRATEGIC RECOMMENDATIONS (Max 3 actionable points)
        ---
        
        Expense Data to Audit:
        {csv_data_string}
        """
        
        try:
            response = self.llm.invoke(prompt)
            return response
        except Exception as e:
            return f"Error during AI analysis: {str(e)}"
