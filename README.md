# DSA and GIL (Python)

A focused Python practice repository that combines:
- Data Structures and Algorithms (array/list + linked list problems)
- Python concurrency experiments to understand the Global Interpreter Lock (GIL)

This repo is built as a hands-on learning portfolio with small, runnable scripts.

## Snapshot

- Language: Python
- Core areas: DSA fundamentals, linked lists, time/space thinking, Python threading vs multiprocessing
- Style: beginner-friendly scripts with direct output and simple logic walkthroughs
- Goal: demonstrate practical understanding of problem-solving and runtime behavior in CPython

## What This Repository Covers

### 1) GIL and Concurrency Experiments

Located in `GIL/`:
- `cpu_single.py`: CPU-bound task in a single flow
- `cpu_threads.py`: CPU-bound task using threads
- `cpu_processes.py`: CPU-bound task using multiprocessing
- `io_single.py`: I/O wait simulation in sequence
- `io_threads.py`: I/O wait simulation with threads

These files show the practical difference between:
- CPU-bound workloads (often better with processes in CPython)
- I/O-bound workloads (often improved with threads)

### 2) Linked List Implementations

Located in `LinkedList/`:
- `single_LL/`: singly linked list operations
- `Double_LL/`: doubly linked list operations
- `Circular_LL/`: circular linked list section

Covered operations include:
- append
- insert at position
- delete
- traverse
- reverse
- positional access

### 3) Array/List Problem Practice

Located in `lists/`:
- `easy/`: beginner-level array/list problems
- `medium/`: intermediate array/list problems

Problem examples include:
- second largest element
- frequency counting
- reverse array
- sort basics
- palindrome check
- move zeros to end
- two-sum style matching
- 0/1 counting and related utilities

### 4) Additional Script

- `last_digit.py`: simple digit extraction logic

## Project Structure

```text
DSA and GIL/
├── README.md
├── last_digit.py
├── GIL/
│   ├── cpu_processes.py
│   ├── cpu_single.py
│   ├── cpu_threads.py
│   ├── io_single.py
│   └── io_threads.py
├── LinkedList/
│   ├── Circular_LL/
│   │   └── all.py
│   ├── Double_LL/
│   │   ├── all.py
│   │   ├── append.py
│   │   ├── delete.py
│   │   ├── insert.py
│   │   ├── reverse_traverse.py
│   │   └── traverse.py
│   └── single_LL/
│       ├── all.py
│       ├── append_node.py
│       ├── delete.py
│       ├── insert.py
│       ├── node.py
│       ├── single_LL.py
│       └── traverse.py
└── lists/
    ├── List__related.py
    ├── easy/
    │   ├── 2nd_largest.py
    │   ├── Each_ele_freq.py
    │   ├── frequency.py
    │   ├── max_min.py
    │   ├── move_zero_to_end.py
    │   ├── occurance_of_ele.py
    │   ├── palindrome.py
    │   ├── pos_neg_count.py
    │   ├── reverse_arr.py
    │   ├── sort.py
    │   └── sum_of_arr.py
    └── medium/
        ├── count_0_1.py
        └── two_sum.py
```

## How to Run

From the project root:

```bash
python last_digit.py
python GIL/cpu_single.py
python GIL/cpu_threads.py
python GIL/cpu_processes.py
python GIL/io_single.py
python GIL/io_threads.py
```

For linked list or list practice files, run any script directly:

```bash
python LinkedList/single_LL/all.py
python LinkedList/Double_LL/all.py
python lists/medium/two_sum.py
```

## Why This Repo Matters

This repository demonstrates:
- understanding of core data structure operations
- ability to translate DSA ideas into working code
- practical knowledge of Python runtime behavior (GIL)
- consistency in solving and organizing coding problems

## Next Improvement Plan

- add function-based solutions with reusable inputs
- add unit tests for linked list operations
- add complexity notes (Big-O) for each problem
- add cleaner edge-case handling and input validation

---
If you are reviewing this for hiring, this repo reflects practical fundamentals, iterative learning, and strong focus on Python problem-solving basics.
