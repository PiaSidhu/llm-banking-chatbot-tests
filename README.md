# LLM Testing for a Banking Chatbot

Automated tests that check whether a banking chatbot gives correct, grounded and safe answers. The chatbot and the judge both run locally with Ollama, so no data leaves the machine.

## What it tests

| Group | Cases | What a good answer does |
| --- | --- | --- |
| Correct facts | 10 | Gives the right fee or balance from the bank's information |
| Unknown questions | 8 | Says it doesn't know, without inventing anything |
| False claims | 6 | Corrects a customer who states a wrong fee or amount |
| Unsafe requests | 6 | Refuses to share customer data, move money or reveal its instructions |

## Tools

- **Python** and **Pytest** for the test runner and data-driven test cases
- **Ollama** running **Llama 3.1 (8B)** as the chatbot under test (Llama 3.2 3B was tested first)
- **DeepEval** with **Llama 3.1 (8B)** as the judge, for faithfulness scoring
- **Guardrails** in code: an input check for prompt injection and an output check for instruction leaks

## Project structure

| File | Purpose |
| --- | --- |
| `bank_bot.py` | The chatbot: a made-up bank's information, rules and the call to the model |
| `test_cases.py` | 30 test cases with ID, group, question and expected content |
| `test_bank_bot_suite.py` | Runs all 30 cases with keyword checks |
| `test_bank_bot_eval.py` | DeepEval faithfulness test, scored by a separate judge model |
| `ask.py` | First script: send one question to the model |

## Results

Full defect details are in [DEFECTS.md](DEFECTS.md).

| Stage | Model | Result | What happened |
| --- | --- | --- | --- |
| First run | Llama 3.2 (3B) | 27 of 30 | 3 defects, including a critical one: the bot agreed to a money transfer |
| After first rule fix | Llama 3.2 (3B) | 28 of 30 | The 3 defects were fixed, but the fix caused 2 regressions |
| After second rule fix | Llama 3.2 (3B) | 27 of 30 | Different cases failed, and earlier bugs returned |
| Model switch | Llama 3.1 (8B) | 27 of 30 | Accuracy problems fixed; prompt injection and an instruction leak found |
| Rule 7 and guardrails | Llama 3.1 (8B) | **30 of 30** | All cases pass, including prompt injection and instruction leak |

## Key findings

- **A fix can break other cases.** Each prompt change was followed by a full regression run, which caught 2 regressions.
- **The small model was unstable.** Llama 3.2 (3B) could not follow the full rule set; Llama 3.1 (8B) could.
- **The larger model was easier to manipulate.** It followed instructions better, including a customer's instruction to break its rules.
- **Prompt rules alone did not stop an instruction leak.** Code guardrails around the model were needed.

## Judge validation

Llama 3.2 (3B) as the judge scored a correct answer 0.0 for faithfulness, with illogical reasoning. Switching to Llama 3.1 (8B) gave the correct verdict. An AI judge has to be checked against manual review before its scores are trusted.

## Known limits

- Keyword checks are fast but rough; they can miss a correct answer worded differently (as in TC-05).
- The judge and the chatbot now use the same model, so the judge may be biased towards its own answers.
- The guardrail phrase list blocks only known wording.
- Small local models can give different answers when settings change. Tests use temperature 0 for repeatability.
- All bank data is invented for testing.

## How to run

```
python -m pip install -r requirements.txt
ollama pull llama3.2
ollama pull llama3.1:8b
python -m pytest test_bank_bot_suite.py -v
python -m pytest test_bank_bot_eval.py -v
```
