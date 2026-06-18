"""."""


def count_frequency(sent_arr: list[str]) -> dict:
    """Returns the count of each word in the array.

    Args:
        sent_arr (list[arr]): array of unique words
    Returns:
        dict
    """
    s = set(sent_arr)
    for i in s:
        yield {i: sent_arr.count(i)}


def remove_stop_words(stop_words: list[str], sent: list[str]) -> str:
    """Returns array of words without stop words.

    Args:
        stop_words (list[str]): Holds the list of stop words to remove
        sent (list[str]): Holds the list of words in a sentence
    Returns: str
    """
    for i in sent:
        if i.lower() not in stop_words:
            yield i


def tokenize(sentence: str) -> list[str]:
    """Generator to return words from sentences.

    Args:
        sentence (str): Holds the sentences to iterate
    Returns:
        list[str]: Array of words in that sentence
    """
    yield sentence.split(" ")


if __name__ == "__main__":
    sen_arr = [
                                "The cat is in the house",
                                "The dog is in the yard",
                                "The cat and the dog",
                                ]
    stop = ["the", "is", "in", "and", "to", "of"]
    res = []
    for i in sen_arr:
        x = tokenize(i)
        y = remove_stop_words(stop, next(x))
        z = count_frequency(list(y))
        res.append(z)
    for i in res:
        for j in i:
            print(j, end=" ")  # noqa: T201
        print("\n")  # noqa: T201
