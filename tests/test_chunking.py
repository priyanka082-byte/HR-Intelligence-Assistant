
from chunking import chunk_text


def test_short_text_is_one_chunk():
    assert chunk_text("one two three", size=80, overlap=20) == ["one two three"]


def test_overlap_repeats_words():
    text = " ".join(str(n) for n in range(10))
    assert chunk_text(text, size=4, overlap=1) == ["0 1 2 3", "3 4 5 6", "6 7 8 9"]


def test_empty_text():
    assert chunk_text("", size=80, overlap=20) == []
