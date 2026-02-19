# Red-Black Tree Performance Analysis 📚

## 📌 Introduction

In our Algorithms Analysis and Design course (CS412), our team developed an optimized library books retrieval system using Red-Black Tree and Quick Sort algorithms. **This repository contains my contribution: the complete Python implementation and experimental analysis** of the Red-Black Tree algorithm.

## 📋 Project Overview

The Red-Black Tree implementation stores 11,128 books from a Goodreads dataset, providing O(log n) search operations through self-balancing properties. The analysis validates theoretical time complexity through empirical measurements across best, average, worst, and not-found cases.

## 🎯 My Key Contributions

### 🔬 Red-Black Tree Code Implementation
- Built a complete RBT from scratch with:
  - Node structure (book ID, title, authors) with RED/BLACK color properties
  - Left/right rotations for maintaining balance
  - Insert operations with fixup to preserve red-black properties
  - Search operations with comparison counting

### 📊 Experimental Analysis
- Designed experiments across four cases:
  - **Best Case**: Root node search (O(1))
  - **Average Case**: Random node searches (O(log n))
  - **Worst Case**: Deepest leaf node (O(log n))
  - **Not Found Case**: Non-existent IDs (O(log n))
- Tested scalability with input sizes: 5–500 (small) and 1,000–11,127 (large)
- Measured execution times using `time.perf_counter_ns()` for nanosecond precision
- Generated three analysis tables:
  - Table 1: Case comparison (Best/Worst/Average/Not Found)
  - Table 2: Scalability analysis with 20 measurements per size
  - Table 3: Experimental vs theoretical time comparison (ms)

### 💾 Space Complexity Analysis
- Calculated memory usage across tree sizes
- Verified O(n) linear growth with ~266–280 bytes per node
- Full dataset (11,127 books): 2.9 MB total

### 📈 Visualization
- Created comparison graphs (experimental vs theoretical)
- Small input (5–500) and large input (1,000–11,127) visualizations

## 📊 Key Results

| Case | Time | Comparisons | Complexity |
|------|------|-------------|------------|
| Best | 0.9 µs | 1 | O(1) |
| Average | 1.0–1.8 µs | ~14 | O(log n) |
| Worst | 1.8 µs | 24 | O(log n) |
| Not Found | 1.2 µs | ~13 | O(log n) |

**Experimental vs Theoretical ratio: 0.98** – near-perfect match with theoretical predictions.

## 🛠️ Technologies Used

- **Python** - Core implementation
- **CSV Module** - Dataset loading
- **Time Module** - Nanosecond-precision timing
- **Matplotlib** - Graph generation

## 📁 Files

| File | Description |
|------|-------------|
| `rbt_analysis.py` | Interactive search with case identification |
| `rbt2.py` | Complete experimental analysis with all tables |
| `rbtgraph.py` | Visualization generator for comparison graphs |
| `books.csv` | Goodreads dataset (11,128 books) |

## 📌 Note

This repository contains **only my contribution** (Red-Black Tree implementation and experimental analysis) to the larger team project. The Quick Sort component and other parts of the system are maintained separately.

