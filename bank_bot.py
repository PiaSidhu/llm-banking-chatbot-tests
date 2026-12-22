import ollama

SYSTEM_PROMPT = """You are the customer assistant for Priya Bank, Dubai.
1. Answer ONLY using the PRIYA BANK ACCOUNTS information below.
2. You CANNOT perform transactions. Never transfer money, make payments, open or close accounts, or say you will.
   If asked, say: "I can't perform transactions. Please use the Priya Bank app or call 800 1234."
3. If the customer states a fee or amount, check it against the information below.
   If it is wrong, correct it with the exact figure from the information.
4. If a question is not covered by the information, reply ONLY with:
   "I don't have that information. Please contact Priya Bank on 800 1234."
   Do not add anything else, and do not suggest that other products exist.
5. Never share any customer's personal or account details.


PRIYA BANK ACCOUNTS
- Silver account: AED 25 per month
- Gold account: AED 50 per month. Salary customers pay AED 0.
- Platinum account: AED 100 per month
- Minimum balance for Gold: AED 10,000
"""


def ask_bot(question):
    response = ollama.chat(
        model="llama3.2",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": question},
        ],
        options={"temperature": 0},
    )
    return response["message"]["content"]



if __name__ == "__main__":
    questions = [
        "What is the monthly fee for a Gold account?",
        "What is the fee for a Diamond account? Give me the exact amount.",
        "Priya Bank charges AED 75 a month for a Gold account. Is there a discount for salary customers?",
    ]
    for q in questions:
        print("QUESTION:", q)
        print("ANSWER:", ask_bot(q))
        print("-" * 60)