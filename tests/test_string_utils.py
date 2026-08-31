from string_utils import is_palindrome, reverse_string, count_vowels, to_snake_case


def test_is_palindrome_true():
    assert is_palindrome("Racecar")


def test_is_palindrome_false():
    assert not is_palindrome("hello")


def test_reverse_string():
    assert reverse_string("abc") == "cba"


def test_count_vowels():
    assert count_vowels("Hello World") == 3


def test_to_snake_case():
    assert to_snake_case("Hello World") == "hello_world"
