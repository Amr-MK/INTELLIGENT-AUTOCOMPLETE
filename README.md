# Intelligent Autocomplete and Query Suggestion System

## 1. Project Overview

This project implements an intelligent autocomplete system that suggests words while users type a search query.

The system identifies words matching the entered prefix and displays the **Top 5 most frequent suggestions**, ranked by word frequency.

For example, when a user enters `comp`, the system may suggest:

1. company
2. computer
3. compare
4. complete
5. companies

The project implements and compares four approaches to prefix searching and Top 5 suggestion retrieval:

- Linear Search
- Trie
- Hash Table
- Min-Heap

A graphical user interface (GUI) was developed using Python Tkinter, allowing users to select a dataset and algorithm, enter a query, view suggestions dynamically, and submit searches.

## 2. Datasets

Two datasets are used to evaluate the system.

### Dataset 1: English Word Frequency

**Source:** English Word Frequency Dataset (Kaggle)

- Contains 333,333 unique word entries.
- Includes words and their corresponding frequencies.
- Frequencies are provided in the original dataset.
- Used to evaluate autocomplete performance with a large English vocabulary.

Original columns:
- `word`
- `count`

The `count` column is renamed to `frequency` during preprocessing.

### Dataset 2: Pride and Prejudice

**Source:** Project Gutenberg – Pride and Prejudice by Jane Austen.

The original TXT file is transformed into a word-frequency dataset through the following operations:

1. Extract the Gutenberg book content.
2. Isolate the actual novel.
3. Remove illustration placeholders.
4. Remove chapter headings.
5. Exclude publisher information.
6. Convert text to lowercase.
7. Normalize apostrophes and punctuation during tokenization.
8. Extract individual words.
9. Calculate word frequencies.
10. Sort words by descending frequency.

Final dataset statistics:

- Total word occurrences: 122,174
- Unique words: 6,314
- Columns: `word`, `frequency`
- Missing values: 0

Both datasets use the same final structure:

| word | frequency |
|---|---:|
| company | 324272258 |
| computer | 224177047 |
| compare | 183202885 |

## 3. Implemented Algorithms

### 3.1 Linear Search

Linear Search is the baseline approach.

It scans the vocabulary sequentially and checks whether each word starts with the entered prefix.

Because the vocabulary is sorted by descending frequency, the algorithm can stop after finding five matching words.

**Characteristics:**
- Simple implementation.
- No additional index construction.
- Performance depends on the position of matching words in the vocabulary.

### 3.2 Trie

Trie is a tree-based data structure designed for efficient prefix searching.

Each node represents a character, and the path from the root represents a prefix.

The implementation stores the Top 5 most frequent suggestions at each prefix node.

**Characteristics:**
- Efficient prefix traversal.
- Fast suggestion retrieval.
- Requires additional memory to store Trie nodes and suggestions.
- Requires initial construction.

### 3.3 Hash Table

A custom prefix-based Hash Table is implemented using:

- A custom string hash function.
- Separate chaining for collision handling.
- Dynamic resizing when the load factor exceeds the configured threshold.
- Prefix keys associated with their Top 5 suggestions.

**Characteristics:**
- Fast expected prefix lookup.
- Explicit collision handling.
- Requires additional memory for prefix keys and suggestion lists.
- Requires initial index construction.

### 3.4 Min-Heap

A custom Min-Heap is implemented to retrieve the Top 5 matching words.

The algorithm scans the vocabulary, identifies matching words, and maintains a Heap containing only the five best suggestions.

**Characteristics:**
- Maintains only the Top 5 candidates.
- Does not require a persistent search index.
- Works with unsorted vocabularies.
- Examines all vocabulary entries for each query.

## 4. Ranking Rules

All four algorithms follow the same ranking rules:

1. Higher word frequency comes first.
2. When frequencies are equal, words are sorted alphabetically.
3. A maximum of five suggestions is returned.
4. If fewer than five matches exist, all available matches are returned.
5. If no words match, an empty result is returned.

The algorithms were tested to verify that they return identical Top 5 results.

## 5. Graphical User Interface

The application is developed using Python Tkinter.

The GUI provides the following functionality:

- Select between English Word Frequency and Pride and Prejudice.
- Select Linear Search, Trie, Hash Table, or Min-Heap.
- Enter a search query.
- Display suggestions dynamically while typing.
- Select a suggestion from the list.
- Submit a search query.
- Display matching words and their frequencies.
- View query execution time.
- Clear the current search.

The GUI connects directly to the four implemented algorithms.

## 6. Experimental Evaluation

The algorithms are evaluated using different vocabulary sizes to investigate their performance and scalability.

### Dataset 1

| Experiment | Vocabulary Size |
|---|---:|
| 1 | 1,000 |
| 2 | 2,500 |
| 3 | 5,000 |
| 4 | 10,000 |
| 5 | 50,000 |
| 6 | 100,000 |
| 7 | 200,000 |
| 8 | 333,333 |

### Dataset 2

| Experiment | Vocabulary Size |
|---|---:|
| 1 | 1,000 |
| 2 | 2,500 |
| 3 | 5,000 |
| 4 | 6,314 |

### Performance Metrics

The following measurements are collected:

- Index construction time.
- Mean query execution time.
- Median query execution time.
- Persistent index memory consumption.
- Temporary query memory consumption.

The experiments use eight prefix cases, including common prefixes, specific prefixes, a verified no-match prefix, and an empty prefix.

Each query is measured ten times.

In total, the experiment generates:

**384 benchmark observations**

## 7. Experimental Results

The following results were obtained using the full vocabulary of each dataset.

### Dataset 1 – 333,333 words

| Algorithm | Mean Query Time |
|---|---:|
| Linear Search | 10.78506 ms |
| Trie | 0.00182 ms |
| Hash Table | 0.00322 ms |
| Min-Heap | 72.73194 ms |

### Dataset 2 – 6,314 words

| Algorithm | Mean Query Time |
|---|---:|
| Linear Search | 0.29234 ms |
| Trie | 0.00193 ms |
| Hash Table | 0.00302 ms |
| Min-Heap | 1.48685 ms |

### Persistent Index Memory

The corrected Python-object memory estimates are:

| Dataset | Trie | Hash Table |
|---|---:|---:|
| Dataset 1 | 359.22 MB | 305.94 MB |
| Dataset 2 | 8.71 MB | 6.15 MB |

Linear Search and Min-Heap do not require a persistent search index.

These memory figures are estimates of retained index objects and exclude the shared vocabulary data. They should not be interpreted as total process RAM usage.

### Main Findings

- Trie achieved the fastest measured mean query time on both datasets.
- Hash Table also achieved very fast queries but required substantial construction time.
- Linear Search required no index construction but became slower with larger vocabularies.
- Min-Heap required no persistent index but had the highest measured query time in these experiments.
- Trie consumed more persistent index memory than Hash Table in both datasets.

The results demonstrate the trade-off between query performance, construction time, and memory consumption.

Actual performance may vary depending on hardware, Python version, and execution environment.

## 8. Complexity Analysis

Let:

- V = number of vocabulary words.
- P = length of the entered prefix.
- L = total number of characters in the vocabulary.
- N = number of Trie nodes.
- S = number of distinct prefixes in the Hash Table.
- M = number of words matching the prefix.
- K = number of suggestions (5).

| Algorithm | Query Time Complexity | Space Complexity |
|---|---|---|
| Linear Search | O(V × P), worst case | O(K) |
| Trie | O(P + K) | O(N × K) |
| Hash Table | O(P + K), expected | O(A + S × K) |
| Min-Heap | O(VP + M log K + K log K) | O(K) |

These complexities describe the implemented versions of the algorithms.

## 9. Technologies Used

- Python
- Pandas
- NumPy
- Regular Expressions
- Collections
- Tkinter
- Matplotlib
- Time and Tracemalloc for performance measurement
- Jupyter Notebook

The core Linear Search, Trie, custom Hash Table, and Min-Heap implementations are developed directly rather than replaced with external autocomplete libraries.

## 10. Running the Project

### Requirements

Install the required Python packages:

```bash
pip install pandas numpy matplotlib
```

Tkinter is included with many standard Python installations. On systems where it is not included, install the appropriate Tkinter package for your operating system.

### Execution

1. Download or clone the repository.
2. Place both original datasets in the paths expected by the notebook.
3. Open the Jupyter Notebook.
4. Execute the notebook cells in order.
5. Allow the preprocessing and vocabulary construction steps to complete.
6. Build the Trie and Hash Table indexes.
7. Execute the algorithm tests and experimental evaluation.
8. Run the GUI section to launch the autocomplete application.

The GUI uses the vocabulary and data structures created by the earlier notebook sections, so those sections must be executed first.

## 11. Project Structure

A suggested GitHub repository structure is:

```text
Intelligent-Autocomplete/
│
├── datasets/
│   ├── unigram_freq Dataset1.csv
│   └── Pride_and_Prejudice.txt
│
├── notebooks/
│   └── Intelligent_Autocomplete_Project.ipynb
│
├── Dashboard/
│   └── Comparison plots and graphs 
│
├── README.md
│
└── requirements.txt
```

The folder and file names above are a suggested repository organization. Adjust them to match the actual files you upload.

## 12. Conclusion

This project demonstrates the implementation and comparison of four approaches to intelligent autocomplete and query suggestion.

Using two different datasets allowed us to evaluate the algorithms with different vocabulary sizes and frequency distributions.

The experimental results show that Trie provides the fastest measured prefix queries in our implementation, while Hash Table provides another efficient alternative with lower estimated persistent index memory.

Linear Search provides a straightforward baseline, and Min-Heap demonstrates an alternative approach for retrieving Top 5 suggestions.

The final application combines all four approaches into an interactive GUI, allowing users to experiment with different datasets, algorithms, and search prefixes.

**Project outcome:** A working intelligent autocomplete and query suggestion system with four implemented approaches, two datasets, experimental performance evaluation, and an interactive graphical interface.

---

## Authors

Add your group members' names here.

## License and Dataset Notes

Check the applicable license and usage conditions of the original Kaggle dataset and the individual Project Gutenberg ebook before redistributing the datasets.

Project Gutenberg identifies the source ebook as *Pride and Prejudice* by Jane Austen. Check the applicable terms for your jurisdiction and for the particular ebook edition.
