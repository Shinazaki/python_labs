import pytest
from tasks import (
    is_pangram,
    group_by_length,
    is_strong_password,
    flatten_list,
    word_frequency,
    divide_elements,
)

####
def test_is_pangram_classic():
    assert is_pangram("The quick brown fox jumps over the lazy dog") == True
    assert is_pangram("Съешь же ещё этих мягких французских булок, да выпей чаю") == True


def test_is_pangram_missing_letters():
    assert is_pangram("The quick brown fox jumps over the lazy cat") == False
    assert is_pangram("Съешь же ещё этих мягких французских булок") == False


def test_is_pangram_empty():
    assert is_pangram("") is False


def test_is_pangram_special_chars_and_case():
    assert is_pangram("123! Pack MY box WITH five dozen liquor jugs... @#$") == True

###
def test_group_by_length_different_lengths():
    words = ["watashi", "wa", "anata", "oppai", "hoshin", "to"]
    assert group_by_length(words) == {
        2: ["wa", "to"],
        5: ["anata" , "oppai"],
        7: ["watashi"],
        6: ["hoshin"],
    }


def test_group_by_length_same_length():
    words = ["one", "two", "six","sev"]
    assert group_by_length(words) == {3: ["one", "two", "six","sev"]}


def test_group_by_length_empty_list():
    assert group_by_length([]) == {}

def test_group_by_length_with_empty_strings():
    words = ["", "a", "", "bc"]
    assert group_by_length(words) == {0: ["", ""], 1: ["a"], 2: ["bc"]}
    
###
def test_strong_password_valid():
    assert is_strong_password("StrongPass1!") == True


def test_strong_password_too_short():
    assert is_strong_password("Ab1!abc") == False


def test_strong_password_no_uppercase():
    assert is_strong_password("weakpass1!") == False


def test_strong_password_no_lowercase():
    assert is_strong_password("WEAKPASS1!") == False


def test_strong_password_no_digits():
    assert is_strong_password("NoDigitsHere!") == False


def test_strong_password_no_special_chars():
    assert is_strong_password("NoSpecial123") == False

###
def test_flatten_list_flat():
    assert flatten_list([1, 2, 3, 4]) == [1, 2, 3, 4]


def test_flatten_list_deeply_nested():
    assert flatten_list([1, [2, [3, 4], 5], 6]) == [1, 2, 3, 4, 5, 6]

def test_flatten_list_with_empty_sublists():
    assert flatten_list([1, [], [2, [], [3]], []]) == [1, 2, 3]


def test_flatten_list_empty():
    assert flatten_list([]) == []

@pytest.fixture
def sample_texts():
    return {
        "mixed_case": "Cat and cat and CAT",
        "punctuation": "Hello, world! Hello... (world)? Yes, yes!",
        "empty": ""
    }


def test_word_frequency_case_insensitive(sample_texts):
    assert word_frequency(sample_texts["mixed_case"]) == {"cat": 3, "and": 2}


def test_word_frequency_ignores_punctuation(sample_texts):
    assert word_frequency(sample_texts["punctuation"]) == {
        "hello": 2,
        "world": 2,
        "yes": 2,
    }


def test_word_frequency_empty_and_punct_only(sample_texts):
    assert word_frequency(sample_texts["empty"]) == {}

###
def test_divide_elements_positive_negative_float():
    assert divide_elements([10, -20, 5.5], 2) == pytest.approx([5.0, -10.0, 2.75])
    assert divide_elements([3, -6, 9], -1.5) == pytest.approx([-2.0, 4.0, -6.0])

def test_divide_elements_empty_list():
    assert divide_elements([], 5) == []

def test_divide_elements_zero_divisor():
    with pytest.raises(ValueError, match="Делитель не может быть равен нулю"):
        divide_elements([1, 2, 3], 0)
