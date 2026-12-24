#!/usr/bin/env python3
"""The merged words: forms of one word share a stem, short words stay whole, and no token is lost."""
from voynich_corpus import split_prefix, stem, stem_tokens, tokens


def test_forms_of_one_word_share_a_stem():
    assert {stem(w) for w in ("qokaiin", "okaiin", "ykaiin", "kaiin")} == {"kaiin"}
    assert split_prefix("qokeedy") == ("qo", "keedy")
    assert split_prefix("ychedy") == ("y", "chedy")


def test_words_without_a_prefix_stay_whole():
    for word in ("ol", "or", "oaiin", "y", "o", "qo", "chol", "daiin", "ok"):
        assert split_prefix(word) == ("", word)


def test_corpus_is_only_relabelled():
    assert [t.word for t in tokens()] == [t.prefix + t.word for t in stem_tokens()]
