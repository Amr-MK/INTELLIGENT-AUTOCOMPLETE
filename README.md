# INTELLIGENT-AUTOCOMPLETE
This project implements an interactive autocomplete system returning up to five frequency-ranked prefix matches via Linear Search, Trie, prefix Hash Table, and Min-Heap on general English and Pride and Prejudice vocabularies with a Tkinter GUI.
INTELLIGENT AUTOCOMPLETE
AND QUERY SUGGESTION SYSTEM
Project Report  |  Data Structures & Algorithms
Group members: ____________________________________
Abstract
This project implements an interactive autocomplete system that returns up to five frequency-ranked words matching a typed prefix. Four approaches were implemented: Linear Search, Trie, a custom prefix Hash Table, and a custom Min-Heap for Top-5 selection. The system was tested on a general English frequency dataset and a vocabulary extracted from Jane Austen’s Pride and Prejudice. A Tkinter GUI allows users to choose the dataset and algorithm, view live suggestions, select a suggestion, and submit a query. Experiments covered 12 vocabulary-size settings and 384 algorithm–prefix observations.
1. Problem definition and objectives
Autocomplete reduces typing effort by suggesting completions as a user enters a prefix. The challenge is to return relevant, correctly ranked suggestions while balancing query speed, construction cost, and memory use as the vocabulary grows.
•	Implement four approaches while preserving identical Top-5 output: Linear Search, Trie, prefix Hash Table, and Min-Heap selection.
•	Use word frequencies to rank matches; break frequency ties alphabetically.
•	Compare query time, index construction time, and memory across two datasets and multiple vocabulary sizes.
•	Build a GUI that demonstrates live suggestions and query submission.
2. Datasets and preparation
Dataset	Source and preparation	Final vocabulary
Dataset 1 – English Word Frequency	Kaggle unigram frequency CSV. Loaded as word/count; validated and standardized to word/frequency. 333,333 rows; no missing, duplicate, or empty words.	333,333 unique words
Dataset 2 – Pride and Prejudice	Original Project Gutenberg TXT, eBook #1342. Extracted book boundaries and novel body; removed 155 illustration blocks, 60 chapter headings, and publisher colophon. Lowercased, normalized curly apostrophes, retained internal apostrophes during tokenization, and counted word frequencies.	122,174 tokens; 6,314 unique words

Dataset 2 preprocessing retained common words (for example, “the” and “and”), split hyphenated forms into separate alphabetic tokens, and preserved internal apostrophes. Both datasets were then sorted by frequency descending and word ascending for ties.

 3. Algorithm design
3.1 Linear Search (baseline)
Scans the frequency-ranked vocabulary and checks word.startswith(prefix). Because the vocabulary is sorted by the agreed ranking rule, it can stop after finding five matches. This is simple and has no separate index, but rare or absent prefixes can require a full scan.
3.2 Trie
A character tree stores shared prefixes. Each node caches up to five highest-ranked completions. Words are inserted in frequency order, so the first five entries cached at a prefix node are its Top 5. Querying follows the prefix path and returns the cached list.
3.3 Prefix Hash Table
A custom hash table with separate chaining stores each prefix as a key and its Top-5 word-frequency entries as the value. The table resizes when its load factor exceeds 0.75. This provides expected fast retrieval but requires constructing and storing many prefix keys.
3.4 Min-Heap
For each query, the method scans the vocabulary, filters words matching the prefix, and maintains a custom Min-Heap of at most five candidates. The root is the worst retained candidate; a better match replaces it. The final five are returned in ranking order. This method has no persistent search index.
4. Theoretical complexity
Notation: V = vocabulary size; P = prefix length; L = total characters in all vocabulary words; N = Trie node count; S = number of distinct stored prefixes; A = total characters in prefix keys; M = number of prefix matches; K = requested suggestions (K = 5).
Approach	Construction	Query time	Additional space
Linear Search	No index	O(V·P) worst case; may stop early after K matches	O(K)
Trie	O(L), with constant-time child lookup assumed	O(P + K)	O(N·K) for nodes and cached suggestions
Prefix Hash Table	Expected O(Σ|w|²) for repeated prefix creation and hashing in this implementation	Expected O(P + K); worst case O(P + S·P + K) with collisions	O(A + S·K)
Min-Heap	No persistent index	O(V·P + M log K + K log K)	O(K)

The Heap is the Top-5 ranking mechanism after prefix filtering; it is not an indexed prefix-navigation structure. Hash Table and Trie are the two indexed approaches. Complexity describes the implemented versions, not every possible variant of these data structures.
5. Shared ranking rule
All methods return at most five matching words ordered by: (1) frequency descending, then (2) word ascending for ties. Trie and Hash Table cache suggestions from frequency-ranked input; Linear Search uses that order to stop early; Min-Heap explicitly selects the best K candidates, including from unsorted input.

 6. Application and correctness testing
6.1 Tkinter GUI
The working single-window GUI lets a user select either dataset and one of the four algorithms, type a query, and receive live Top-5 suggestions. The user can select a suggestion, submit the query, or clear the input. A separate Search Results table displays the matching words and their frequencies, along with the selected dataset, algorithm, result count, and measured query time. Search results are vocabulary completions, not passages from the novel.
6.2 Correctness checks
Validation	Observed result
Dataset 1 and Dataset 2 loading and vocabulary validation	Passed; 333,333 and 6,314 unique entries respectively.
Linear Search tests on both datasets	Passed for common, specific, rare, uppercase, and empty prefixes.
Trie vs Linear Search	Identical Top-5 results on both datasets.
Hash Table vs Linear Search	Identical results; forced small-capacity collision/resizing test passed.
Min-Heap vs the other methods	Identical results; also tested on an unsorted sample vocabulary.
Integrated comparison and independent ranking reference	All four methods agreed across nine prefix cases on each dataset; Top-5 ranking checks passed.

7. Experimental methodology
Vocabulary subsets were taken from the most-frequent-first sorted lists. Dataset 1 was evaluated at 1,000; 2,500; 5,000; 10,000; 50,000; 100,000; 200,000; and 333,333 words. Dataset 2 was evaluated at 1,000; 2,500; 5,000; and 6,314 words. Therefore, 1,000, 2,500, and 5,000 provide equal-size cross-dataset comparisons.
Eight prefixes were benchmarked: a, app, comp, pre, inter, xyz, zzzxq (verified no-match), and the empty prefix. Each algorithm–prefix combination was timed for ten repetitions. The experiment produced 12 vocabulary configurations × 4 algorithms × 8 prefixes = 384 observations. Correctness was checked before timing. Mean and median timings were measured with perf_counter; tracemalloc captured temporary query allocations.
Index construction and retained index memory were measured for Trie and Hash Table. Linear Search and Min-Heap have no persistent index, so their index-build time and index-memory fields are zero by design. Memory was estimated from Python object sizes and excludes the shared vocabulary objects; it is not process RSS.
7.1 Measurement caution
Very small Trie and Hash Table query times are sensitive to interpreter, hardware, timer resolution, and measurement overhead. Linear Search and Min-Heap show large per-prefix variation because sorted input can make common prefixes terminate early, while rare or absent prefixes may scan much of the vocabulary. The ten-repeat benchmark is informative but should not be treated as a hardware-independent performance guarantee.

 8. Experimental results
The following full-vocabulary results are arithmetic means across the eight tested prefixes, where each prefix time is itself averaged over ten repetitions.
8.1 Mean query time
Dataset / full size	Linear Search	Trie	Hash Table	Min-Heap
Dataset 1 / 333,333	10.78506 ms	0.00182 ms	0.00322 ms	72.73194 ms
Dataset 2 / 6,314	0.29234 ms	0.00193 ms	0.00302 ms	1.48685 ms

 
Figure 1. Mean query times at each dataset’s full vocabulary size; the vertical axis is logarithmic.
8.2 Index construction time
Dataset	Trie build	Hash Table build
Dataset 1 (333,333 words)	8,734.93 ms (8.73 s)	49,255.59 ms (49.26 s)
Dataset 2 (6,314 words)	106.16 ms	283.03 ms

 
Figure 2. Index build times for the two indexed approaches (logarithmic vertical axes).
At the full sizes, Trie had the lowest mean query time in both datasets. Hash Table was also fast but took longer to construct. Linear Search had no index-building cost. Min-Heap was slowest because it scans the vocabulary for every query.

 9. Memory results and discussion
A separate fresh object-size audit counted Trie nodes, prefix keys, suggestion containers, and stored suggestion tuples. The values below are estimated retained index memory; shared vocabulary strings and frequency integers are excluded.
Dataset	Trie memory	Hash Table memory	Difference
Dataset 1 (333,333 words)	359.22 MB	305.94 MB	Trie +53.28 MB
Dataset 2 (6,314 words)	8.71 MB	6.15 MB	Trie +2.56 MB

 
Figure 3. Estimated persistent index memory for Trie and Hash Table.
9.1 Discussion
•	Trie: fastest measured queries in both datasets, but it required more persistent memory than the prefix Hash Table and an upfront build.
•	Hash Table: fast expected prefix lookup and lower estimated index memory than Trie in these measurements, but its prefix index was expensive to construct.
•	Linear Search: simplest approach with no index cost; actual time depends on how early five matches occur in the frequency-ranked vocabulary.
•	Min-Heap: retains only K candidates, so auxiliary space is small, but the current method scans the vocabulary for every query and was slowest in the tests.
9.2 Limitations
Dataset subsets are deterministic top-frequency prefixes, not random samples; this reflects the application’s frequency-ranked use case but may not represent every vocabulary composition. Results were collected in one notebook environment with ten repetitions per prefix. Python object-size estimates exclude shared vocabulary objects and allocator/process overhead. Query timing at microsecond scale is environment-sensitive. The GUI searches a word-frequency vocabulary and returns matching words/frequencies; it does not retrieve full-text passages.
10. Conclusion
The project delivered a working autocomplete application using two datasets and four implemented approaches. All four methods returned identical frequency-ranked Top-5 suggestions in the correctness tests. In the measured full-vocabulary experiments, Trie offered the fastest queries, while Hash Table used less estimated persistent memory. Linear Search remained the simple baseline, and Min-Heap demonstrated Top-K selection without an index but incurred full vocabulary scanning. The best choice depends on lookup speed, index build cost, available memory, and query workload.
Data sources
1. English Word Frequency dataset (Kaggle), unigram_freq CSV supplied for this project.
2. Austen, Jane. Pride and Prejudice. Project Gutenberg eBook #1342, original plain-text file supplied for this project.
