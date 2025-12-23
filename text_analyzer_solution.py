"""
Text Analyzer - SOLUTION
This is the complete implementation for reference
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
        # Read the file content
        try:
            with open(filepath, 'r') as f:
                text = f.read()
        except FileNotFoundError:
            raise FileNotFoundError(f"File not found: {filepath}")

        # Extract words from the text
        words = self._extract_words(text)

        # Handle empty file case
        if not words:
            return {
                'total_words': 0,
                'unique_words': 0,
                'average_word_length': 0.0,
                'top_words': []
            }

        # Calculate total word count
        total_words = len(words)

        # Calculate unique word count
        unique_words = len(set(words))

        # Calculate average word length
        total_length = sum(len(word) for word in words)
        average_word_length = round(total_length / total_words, 2)

        # Find top 5 most common words
        word_counter = Counter(words)
        top_words = word_counter.most_common(5)

        # Return results as a dictionary
        return {
            'total_words': total_words,
            'unique_words': unique_words,
            'average_word_length': average_word_length,
            'top_words': top_words
        }

    def _clean_word(self, word: str) -> str:
        """
        Clean a word by removing punctuation and converting to lowercase

        Args:
            word: The word to clean

        Returns:
            Cleaned word in lowercase
        """
        # Remove punctuation using regex - keep only alphanumeric characters
        cleaned = re.sub(r'[^\w]', '', word)
        # Convert to lowercase
        return cleaned.lower()

    def _extract_words(self, text: str) -> List[str]:
        """
        Extract and clean all words from text

        Args:
            text: The text to extract words from

        Returns:
            List of cleaned words
        """
        # Split text into words (by whitespace)
        raw_words = text.split()

        # Clean each word and filter out empty strings
        cleaned_words = []
        for word in raw_words:
            cleaned = self._clean_word(word)
            if cleaned:  # Only add non-empty words
                cleaned_words.append(cleaned)

        return cleaned_words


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
