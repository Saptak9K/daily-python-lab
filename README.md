# daily-python-lab

[![tests](https://github.com/Saptak9K/daily-python-lab/actions/workflows/tests.yml/badge.svg)](https://github.com/Saptak9K/daily-python-lab/actions/workflows/tests.yml)

A daily practice lab for data structures and algorithms in Python. Every solution
is a small, typed module with a docstring (problem, approach, complexity) and
`pytest` tests, so the repo doubles as a quick reference.

## Solutions

| Topic   | Problem                                                  | Approach              | Time   | Space |
|---------|----------------------------------------------------------|-----------------------|--------|-------|
| Arrays  | [Two Sum](arrays/two_sum.py)                             | Hash map              | O(n)   | O(n)  |
| Arrays  | [Maximum Subarray](arrays/max_subarray.py)               | Kadane's algorithm    | O(n)   | O(1)  |
| Strings | [Valid Anagram](strings/valid_anagram.py)                | Character counts      | O(n)   | O(k)  |
| Strings | [Valid Parentheses](strings/valid_parentheses.py)        | Stack                 | O(n)   | O(n)  |
| Graphs  | [Number of Islands](graphs/number_of_islands.py)         | Iterative DFS         | O(r·c) | O(r·c)|

## Run the tests

```bash
pip install -r requirements.txt
pytest
```

## Conventions

- One problem per file, in a folder named for its topic.
- Docstring states the problem, the approach and the complexity.
- Every solution has tests covering normal, edge and failure cases.
- Small, descriptive commits, e.g. `Add two-sum with hash map (O(n))`.

## Roadmap

- [ ] Linked lists, stacks and queues
- [ ] Binary search and sorting
- [ ] Trees and BFS
- [ ] Dynamic programming
- [ ] Heaps and tries

## License

MIT
