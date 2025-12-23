"""
Text Analyzer - analyzes text files and provides statistics
"""
import re
from collections import Counter
from typing import Dict, List, Tuple


class TextAnalyzer:
    """Analyzes text files and provides various statistics"""

    def __init__(self):
        """Initialize the TextAnalyzer"""
        pass

    def analyze(self, filepath: str) -> Dict:
        """
        Analyze a text file and return statistics

        Args:
            filepath: Path to the text file to analyze

        Returns:
            Dictionary containing:
                - total_words: Total number of words
                - unique_words: Number of unique words (case-insensitive)
                - average_word_length: Average length of words (rounded to 2 decimals)
                - top_words: List of top 5 most common words as (word, count) tuples
        """
        # TODO: Read the file content
        # Hint: Use open() with 'r' mode and handle potential file errors

        # TODO: Extract words from the text
        # Hint: Consider using regex or string methods to split and clean words
        # Remember to handle punctuation and convert to lowercase

        # TODO: Calculate total word count

        # TODO: Calculate unique word count

        # TODO: Calculate average word length

        # TODO: Find top 5 most common words
        # Hint: collections.Counter might be helpful here

        # TODO: Return results as a dictionary
        pass

    def _clean_word(self, word: str) -> str:
        """
        Clean a word by removing punctuation and converting to lowercase

        Args:
            word: The word to clean

        Returns:
            Cleaned word in lowercase
        """
        # TODO: Remove punctuation and convert to lowercase
        # Hint: You can use regex or string methods like strip()
        pass

    def _extract_words(self, text: str) -> List[str]:
        """
        Extract and clean all words from text

        Args:
            text: The text to extract words from

        Returns:
            List of cleaned words
        """
        # TODO: Split text into words and clean each word
        # Remember to filter out empty strings
        pass


def main():
    """Example usage of TextAnalyzer"""
    analyzer = TextAnalyzer()

    # Create a sample file for testing
    sample_text = """Hello world! Hello Python.
Python is amazing."""

    with open('sample.txt', 'w') as f:
        f.write(sample_text)

    # Analyze the sample file
    results = analyzer.analyze('sample.txt')
    print("Analysis Results:")
    print(f"Total words: {results['total_words']}")
    print(f"Unique words: {results['unique_words']}")
    print(f"Average word length: {results['average_word_length']}")
    print(f"Top 5 words: {results['top_words']}")


if __name__ == '__main__':
    main()
