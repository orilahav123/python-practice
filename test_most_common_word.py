import pytest
from most_common_word import most_common_word


def test_regular_sentence():
    assert most_common_word("the cat and the dog and the bird") == "the"
   
def test_tie_returns_first():
    assert most_common_word("a b a b") == "a"
    
def test_single_word():   
    assert most_common_word("hello") == "hello"
    
def test_empty_sentence():
      with pytest.raises(ValueError):
        most_common_word("")
