"""
Tests for TextAnalyzer
"""
import os
import pytest
from text_analyzer import TextAnalyzer


@pytest.fixture
def analyzer():
    """Create a TextAnalyzer instance for testing"""
    return TextAnalyzer()


@pytest.fixture
def temp_file(tmp_path):
    """Create a temporary file for testing"""
    file_path = tmp_path / "test.txt"
    return str(file_path)


def test_simple_text(analyzer, temp_file):
    """Test analysis of simple text"""
    with open(temp_file, 'w') as f:
        f.write("Hello world")

    results = analyzer.analyze(temp_file)

    assert results['total_words'] == 2
    assert results['unique_words'] == 2
    assert results['average_word_length'] == 5.0
    assert len(results['top_words']) == 2


def test_case_insensitive(analyzer, temp_file):
    """Test that word counting is case-insensitive"""
    with open(temp_file, 'w') as f:
        f.write("Hello hello HELLO")

    results = analyzer.analyze(temp_file)

    assert results['total_words'] == 3
    assert results['unique_words'] == 1
    assert results['top_words'][0] == ('hello', 3)


def test_punctuation_handling(analyzer, temp_file):
    """Test that punctuation is handled correctly"""
    with open(temp_file, 'w') as f:
        f.write("Hello, world! Hello.")

    results = analyzer.analyze(temp_file)

    assert results['total_words'] == 3
    assert results['unique_words'] == 2
    # 'hello' should appear twice
    top_word = results['top_words'][0]
    assert top_word[0] == 'hello'
    assert top_word[1] == 2


def test_multiline_text(analyzer, temp_file):
    """Test analysis of multi-line text"""
    with open(temp_file, 'w') as f:
        f.write("Hello world!\nHello Python.\nPython is amazing.")

    results = analyzer.analyze(temp_file)

    assert results['total_words'] == 7
    assert results['unique_words'] == 5


def test_top_words_order(analyzer, temp_file):
    """Test that top words are ordered by frequency"""
    with open(temp_file, 'w') as f:
        f.write("apple apple apple banana banana cherry")

    results = analyzer.analyze(temp_file)

    top_words = results['top_words']
    assert top_words[0] == ('apple', 3)
    assert top_words[1] == ('banana', 2)
    assert top_words[2] == ('cherry', 1)


def test_average_word_length(analyzer, temp_file):
    """Test average word length calculation"""
    with open(temp_file, 'w') as f:
        # Words: "hi" (2), "there" (5) - average = 3.5
        f.write("hi there")

    results = analyzer.analyze(temp_file)

    assert results['average_word_length'] == 3.5


def test_empty_file(analyzer, temp_file):
    """Test analysis of empty file"""
    with open(temp_file, 'w') as f:
        f.write("")

    results = analyzer.analyze(temp_file)

    assert results['total_words'] == 0
    assert results['unique_words'] == 0
    assert results['average_word_length'] == 0.0
    assert results['top_words'] == []


def test_whitespace_only(analyzer, temp_file):
    """Test file with only whitespace"""
    with open(temp_file, 'w') as f:
        f.write("   \n\n  \t  ")

    results = analyzer.analyze(temp_file)

    assert results['total_words'] == 0
    assert results['unique_words'] == 0


def test_example_from_readme(analyzer, temp_file):
    """Test the example from README"""
    with open(temp_file, 'w') as f:
        f.write("Hello world! Hello Python.\nPython is amazing.")

    results = analyzer.analyze(temp_file)

    assert results['total_words'] == 7
    assert results['unique_words'] == 5
    assert results['average_word_length'] == 5.71
    # Check top words (order matters for equal counts)
    top_words_dict = {word: count for word, count in results['top_words']}
    assert top_words_dict['hello'] == 2
    assert top_words_dict['python'] == 2
