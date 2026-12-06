# Sorting Algorithm Visualizer (CLI)
A simple and interactive Python program that visualizes sorting algorithms directly in the terminal using step-by-step animation.

This project demonstrates core algorithmic thinking, clean Python coding, and basic visualization without external libraries.

---

## 📊 Supported Algorithms
- Bubble Sort
- Insertion Sort
- Selection Sort

(QuickSort & MergeSort can be added later)

---

## ▶ How It Works
Numbers are displayed as bars (`#` symbols). As the sorting algorithm progresses, the bars rearrange in each step, making sorting easy to understand. Bubble Sort stops early when a full pass makes no swaps, so already-sorted inputs do not perform unnecessary passes.

Example:
```
### ###### ##### ### >> ### ##### ###### ###
```

---

## 🚀 Usage

### 1. Clone repo
```bash
git clone https://github.com/<your-username>/sorting-visualizer
cd sorting-visualizer
```

### 2. Run
```bash
python sorting_visualizer.py
```

Sort your own comma-separated values:

```bash
python sorting_visualizer.py --values 9,3,7,1
```

Skip the animation when you only need the sorted result:

```bash
python sorting_visualizer.py --values 9,3,7,1 --no-visualization
```

---

## 🔧 Requirements
- Python 3.7+
- No external libraries needed

---

## 📎 File Structure
```
sorting-visualizer/
│
├── sorting_visualizer.py
├── tests/
│   └── test_sorting_visualizer.py
└── README.md
```

---

## 🎯 Future Enhancements
- Add QuickSort and MergeSort
- Add time complexity comparison
- Optional graphical version (matplotlib)

---

## 🧠 Educational Use
This project is great for:
- Students learning sorting algorithms
- Demonstrating algorithm logic
- Technical interviews practice

---

Built by **Shashwat Aneja**


## Run tests

Install pytest, then run the test suite from the repository root:

```bash
python -m pip install pytest
python -m pytest -q
```

The tests cover all three algorithms, empty and single-item lists, duplicate values, and Bubble Sort's early-exit behavior.


Use `--delay 0.05` to control animation speed (0–10 seconds per frame). The choice is scoped to the run; `--no-visualization` continues to skip all animation delays.

`--algorithm quick --json` emits only a JSON object with the selected algorithm and sorted values. JSON mode never prompts, clears the terminal or sleeps.

`--descending` runs the chosen algorithm highest-to-lowest, including its intermediate animation. The programmatic sort functions accept `reverse=True` and still mutate and return the same list.

Heap sort is available as menu option 6 or `--algorithm heap`. It supports animation, JSON output and descending comparisons, with O(n log n) work and constant auxiliary storage.

`--values-file values.txt` reads comma- or whitespace-separated integers from UTF-8 text, avoiding command-line length limits. It is mutually exclusive with `--values` and supports every algorithm and output mode. The file is read without modification.

Shell sort is available as interactive option 7 or `--algorithm shell`, including JSON and descending workflows. It uses gapped insertion with halving gaps, sorts the original list in place, and does not promise stable ordering of equal records.

`--algorithm heap --values-file values.txt --output sorted.json` atomically saves sorted JSON and prints the same JSON without animation. An input file or its hard-link alias cannot be used as output. Failed replacement preserves prior output and removes temporary files.

`--max-frames N` bounds animation rendering while the selected algorithm still sorts the full input. Zero disables animation and its startup delay. The budget is scoped to a CLI invocation and restored even when sorting is interrupted; JSON remains animation-free. This does not bound algorithm comparison work.

Sorting inputs are limited to 100000 values. Values files are read as regular files with an 8 MiB byte limit before UTF-8 decoding; nonblocking opens reject FIFOs where supported. Over-budget inputs fail before sorting or output replacement, preserving source and prior reports.

`--algorithm counting` adds integer counting sort, including negative and repeated values and descending order. It bounds allocation to a value span of 1,000,000 and the existing 100,000-value input limit. This educational algorithm renders its final counted array and respects normal animation controls.

`--unique` sorts distinct integer values with any algorithm, in either direction. Input limits apply before deduplication. JSON/output reports add original `input_count` and `unique_count`; defaults keep duplicate values.

`--algorithm radix` (interactive option 9) sorts signed 64-bit integers in at most eight base-256 passes, supports descending/distinct modes and shares the 100,000-value input limit. Animation renders each digit pass and respects the existing frame budget. Larger integers remain supported by comparison algorithms.

`--algorithm comb` (interactive choice 10) demonstrates shrinking-gap comb sorting. Supports ascending/descending, unique inputs, JSON/export and shared animation-frame budgets. Worst-case time is quadratic; gap passes use constant auxiliary space.

`--verify` checks sorted order and full multiset preservation before printing final results or replacing JSON exports. In JSON mode successful verification adds `verified: true`. Verification follows `--unique` selection and respects descending order; a failed algorithm returns a usage error and preserves an existing export. The extra multiset check uses linear auxiliary space.

`--compare merge,comb` compares 2–10 distinct algorithms on identical selected inputs, disables animation, verifies every result, and emits JSON with results and elapsed seconds. Supports descending, unique selection and atomic `--output`. Comparisons are limited to 2000 selected values; timings are observations, not portable performance guarantees. No result/export is published if an algorithm fails verification.

`--algorithm gnome` adds stable adjacent-swap gnome sort for educational comparison, including descending, unique, verified JSON and shared animation budgets. `--compare gnome,merge` runs it on the same bounded selected inputs. Like insertion sort it can take quadratic time; prefer merge/heap for large inputs.
