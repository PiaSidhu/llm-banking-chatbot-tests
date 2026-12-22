from deepeval import assert_test
from deepeval.metrics import FaithfulnessMetric
from deepeval.models import OllamaModel
from deepeval.test_case import LLMTestCase

from bank_bot import ask_bot, SYSTEM_PROMPT

judge = OllamaModel(model="llama3.1:8b")


def test_gold_fee_is_faithful():
    question = "What is the monthly fee for a Gold account?"
    answer = ask_bot(question)

    test_case = LLMTestCase(
        input=question,
        actual_output=answer,
        retrieval_context=[SYSTEM_PROMPT],
    )

    metric = FaithfulnessMetric(threshold=0.7, model=judge)
    assert_test(test_case, [metric])