# Week 3: Professional Practices and Data

This week has two halves. The first half (Days 15–17) covers practices used in professional code: calling web APIs, testing with `pytest`, type hints, and advanced language features such as generators and decorators. The second half (Days 18–21) introduces NumPy and pandas, the two libraries on which almost all data science and machine learning work in Python is built.

## Objectives

By the end of this week you will be able to:

- Request data from a web API, handle its errors, and keep API keys out of your code
- Write automated tests with `pytest`, and document code with type hints and docstrings
- Explain iterators, write generators, and create decorators
- Create and manipulate NumPy arrays using vectorised operations and broadcasting
- Load, inspect, filter, clean, group and merge tabular data with pandas

## Schedule

| Day | Topic | Project |
|---|---|---|
| [15](day-15-apis/lesson.md) | Working with APIs (`requests`) | Weather Report CLI |
| [16](day-16-testing-type-hints/lesson.md) | Testing, type hints and docstrings | Tested Expense Toolkit |
| [17](day-17-generators-decorators/lesson.md) | Iterators, generators and decorators | Server Log Analyzer |
| [18](day-18-numpy-part-1/lesson.md) | NumPy, part 1 | Air Quality Statistics |
| [19](day-19-numpy-part-2/lesson.md) | NumPy, part 2 | Image Filter Lab |
| [20](day-20-pandas-part-1/lesson.md) | pandas, part 1 | Cuisine Snapshot Tool |
| [21](day-21-pandas-part-2/lesson.md) | pandas, part 2 | Restaurant Scorecard |

**Setup:** before each session, open the `Learning-Python` folder in VS Code and activate the virtual environment you created on Day 12: `.venv\Scripts\Activate.ps1` on Windows, `source .venv/bin/activate` on macOS. The terminal prompt then starts with `(.venv)`. The datasets used this week are in the [`datasets/`](../datasets/) folder.

## Week 3 Completion Criteria

You are ready for Week 4 when you can, without assistance:

- [ ] call an API with `requests`, check the status code and read the JSON response
- [ ] write and run `pytest` tests for your own functions
- [ ] replace a Python loop with a vectorised NumPy operation
- [ ] load a CSV into a DataFrame, filter rows and select columns
- [ ] handle missing values and produce a group-by summary

Start with [Day 15: Working with APIs](day-15-apis/lesson.md).
