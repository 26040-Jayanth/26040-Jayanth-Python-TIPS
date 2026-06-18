"""."""
import pytest

from task_02 import sentence_gen as sg


@pytest.mark.parametrize(("sent", "op"),
                         [("The cat is in the house",
                           ["The", "cat", "is", "in", "the", "house"]),
                             ("The man is in the office",
                              ["The", "man", "is", "in", "the", "office"])])
def test_tokenize(sent: str, op: list[str]) -> None:
    """."""
    result = sg.tokenize(sent)

    assert result == op


def test_remove_stop_words() -> None:
    """."""
    stop = ["the", "is", "in", "and", "to", "of"]
    words = ["The", "cat", "is", "in", "the", "house"]

    result = list(sg.remove_stop_words(stop, words))

    assert result == ["cat", "house"]


def test_count_frequency() -> None:
    """."""
    words = ["cat", "house", "cat"]

    result = list(sg.count_frequency(words))

    assert {"cat": 2} in result
    assert {"house": 1} in result
    assert len(result) == 2


def test_full_pipeline() -> None:
    """."""
    sentence = "The cat and the dog"
    stop = ["the", "is", "in", "and", "to", "of"]

    tokens = list(sg.tokenize(sentence))[0]
    filtered = list(sg.remove_stop_words(stop, tokens))
    freq = list(sg.count_frequency(filtered))

    assert {"cat": 1} in freq
    assert {"dog": 1} in freq
    assert len(freq) == 2
