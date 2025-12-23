# Text Analyzer - Pair Programming Exercise

## Overview
Build a Python program that analyzes text files and generates statistics about their content.

## Problem Description
Create a `TextAnalyzer` class that can read a text file and provide the following statistics:

1. **Total word count** - Count the total number of words in the file
2. **Unique word count** - Count how many unique words appear (case-insensitive)
3. **Most common words** - Return the top N most frequently occurring words
4. **Average word length** - Calculate the average length of words in the file

## Requirements

### Core Functionality
- Implement a `TextAnalyzer` class with an `analyze(filepath)` method
- Words should be counted case-insensitively (e.g., "The" and "the" are the same word)
- Punctuation should be handled appropriately (e.g., "hello," should be counted as "hello")
- The analyzer should return results as a dictionary with keys:
  - `total_words`: int
  - `unique_words`: int
  - `average_word_length`: float (rounded to 2 decimal places)
  - `top_words`: list of tuples [(word, count), ...] for top 5 words

### Edge Cases to Consider
- Empty files
- Files with only whitespace
- Very short files (1-2 words)

## Getting Started

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run tests:
   ```bash
   pytest
   ```

3. The starter code is in `text_analyzer.py`
4. Tests are in `test_text_analyzer.py`

## Example

Given a file `sample.txt` with content:
```
Hello world! Hello Python.
Python is amazing.
```

The analyzer should return:
```python
{
    'total_words': 7,
    'unique_words': 5,
    'average_word_length': 5.71,
    'top_words': [('hello', 2), ('python', 2), ('world', 1), ('is', 1), ('amazing', 1)]
}
```

## Time Expectation
This exercise is designed to take 30-45 minutes. We'll work together to implement and test the solution.

## Extension Ideas (if time permits)
- Add support for analyzing multiple files
- Add character count statistics
- Identify longest/shortest words
- Calculate reading time estimate
