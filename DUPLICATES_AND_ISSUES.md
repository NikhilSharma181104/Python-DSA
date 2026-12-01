# Duplicates, Misfiled Items, and Structural Issues (Report Only)

## 1. Duplicate / Overlapping Files Across Topics
- **flood_fill**:
  - `Phase_1_Data_Structures/05_2D_Arrays/02_Algorithms/01_flood_fill.py`
  - `Phase_1_Data_Structures/08_Recursion/02_Algorithms/02_flood_fill.py`
- **generate_parentheses**:
  - `Phase_1_Data_Structures/08_Recursion/02_Algorithms/03_generate_parentheses.py`
  - `Phase_2_Patterns/08_Recursion/04_Problems/02_Medium/04_generate_parentheses.py`
- **number_of_islands**:
  - `Phase_2_Patterns/05_2D_Arrays/04_Problems/03_Island_Problems/01_number_of_islands.py`
  - `Phase_2_Patterns/15_Graphs/04_Problems/02_Medium/01_number_of_islands.py`
- **unique_paths** & **min_path_sum**:
  - `Phase_2_Patterns/05_2D_Arrays/04_Problems/02_Matrix_DP/01_unique_paths.py` vs `Phase_2_Patterns/17_DP/04_Problems/02_Medium/03_unique_paths.py`
  - `Phase_2_Patterns/05_2D_Arrays/04_Problems/02_Matrix_DP/02_minimum_path_sum.py`
- **kmp** & **rabin_karp**:
  - `Phase_1_Data_Structures/06_Strings/01_Concept/03_Searching/03_kmp_algorithm.py` vs `Phase_2_Patterns/06_Strings/02_Algorithms/01_kmp_algorithm.py` & `03_Patterns/04_Pattern_Matching/01_kmp_algorithm.py`
  - `Phase_1_Data_Structures/06_Strings/01_Concept/03_Searching/04_rabin_karp.py` vs `Phase_2_Patterns/06_Strings/02_Algorithms/02_rabin_karp.py` & `03_Patterns/04_Pattern_Matching/02_rabin_karp.py`
- **kadane** & **dutch_national_flag**:
  - `Phase_1_Data_Structures/04_Arrays/03_Algorithms/01_kadanes_algorithm.py` vs `Phase_2_Patterns/04_Arrays/02_Patterns/04_Kadanes_Subarray/01_Max_Subarray_Sum/01_maximum_subarray.py` & `Phase_2_Patterns/17_DP/03_Patterns/01_1D_DP/02_kadane.py`
  - `Phase_1_Data_Structures/04_Arrays/03_Algorithms/03_dutch_national_flag.py` vs `Phase_2_Patterns/04_Arrays/02_Patterns/01_Two_Pointers/03_Partition_Dutch_Flag/01_sort_colors.py`
- **floyd_cycle_detection**:
  - `Phase_1_Data_Structures/04_Arrays/03_Algorithms/05_floyd_cycle_detection.py` vs `Phase_1_Data_Structures/09_Linked_List/02_Algorithms/01_floyds_cycle_detection.py`
- **Cross-topic duplicate problems** (non-exhaustive highlights):
  - `group_anagrams` (5 copies across `04_Arrays`, `06_Strings`, `07_HashMap`)
  - `subarray_sum_equals_k` (4 copies across `04_Arrays` and `07_HashMap`)
  - `two_sum` (4 copies across `04_Arrays` and `07_HashMap`)
  - `task_scheduler` (4 copies across `11_Queue_Deque`, `13_Heap`, `16_Greedy`)
  - `word_break` (4 copies across `06_Strings`, `14_Trie`, `17_DP`)
  - `sliding_window_maximum` (3 copies across `04_Arrays` and `11_Queue_Deque`)
  - `jump_game` (3 copies across `04_Arrays` and `16_Greedy`)
  - `top_k_frequent` (3 copies across `07_HashMap` and `13_Heap`)
  - `single_number` / `single_number_ii` (duplicated between `03_Bit_Manipulation` and `04_Arrays`)
  - `best_time_buy_sell_stock`, `count_of_range_sum`, `fibonacci`, `implement_queue_using_stacks`, `sliding_window_median`, `stock_span`, `trapping_rain_water`, `valid_anagram`, `word_search`

## 2. Misfiled Difficulty
- `Phase_2_Patterns/07_HashMap/03_Problems/03_Hard/01_ransom_note.py` — `ransom_note` (LeetCode 383) is an Easy frequency-counting problem filed under `03_Hard`.

## 3. Stray / Non-Curriculum Files
- `Phase_1_Data_Structures/12_Trees/01_Concept/01_Basics/tempCodeRunnerFile.py` — Code Runner temporary artifact.

## 4. Phase 1 Files That Are Pattern-Level (Candidates for Phase 2)
- `Phase_1_Data_Structures/06_Strings/01_Concept/03_Searching/03_kmp_algorithm.py` & `04_rabin_karp.py` (pattern-matching algorithms inside `01_Concept/03_Searching`)
- `Phase_1_Data_Structures/04_Arrays/03_Algorithms/01_kadanes_algorithm.py` & `03_dutch_national_flag.py` (overlap with Phase 2 `04_Kadanes_Subarray` and `03_Partition_Dutch_Flag`)
- `Phase_1_Data_Structures/14_Trie/02_Algorithms/02_word_break.py` (DP/Trie pattern-level problem)

## 5. Phase 1 `02_Algorithms/00_Algorithms_Overview.md` Referencing Phase 2 Algorithms
- `Phase_1_Data_Structures/06_Strings/02_Algorithms/00_Algorithms_Overview.md` (lines 14–17 list `01_kmp_algorithm.py`, `02_rabin_karp.py`, `03_z_algorithm.py`, `04_boyer_moore.py`, which were moved to `Phase_2_Patterns/06_Strings/02_Algorithms/`).
- `Phase_1_Data_Structures/15_Graphs/02_Algorithms/00_Algorithms_Overview.md` (lines 13–16 list `03_dijkstra.py`, `04_bellman_ford.py`, `05_floyd_warshall.py`, `06_union_find.py`, which were moved to `Phase_2_Patterns/15_Graphs/02_Algorithms/`).
