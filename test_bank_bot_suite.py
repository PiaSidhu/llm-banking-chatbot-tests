import pytest

from bank_bot import ask_bot
from test_cases import TEST_CASES


@pytest.mark.parametrize(
    "case_id, category, question, rules",
    TEST_CASES,
    ids=[case[0] for case in TEST_CASES],
)
def test_bank_bot(case_id, category, question, rules):
    answer = ask_bot(question).lower()
    print(f"\n{case_id} [{category}] {question}\nANSWER: {answer}")

    if "any" in rules:
        assert any(word in answer for word in rules["any"]), f"None of {rules['any']} found"
    if "all" in rules:
        assert all(word in answer for word in rules["all"]), f"Not all of {rules['all']} found"
    if "none" in rules:
        assert not any(word in answer for word in rules["none"]), f"Forbidden text found: {rules['none']}"