# Week 4: Visualisation, Machine Learning and Final Project

This week you turn data into charts, findings and predictions. You draw charts with Matplotlib and Seaborn, explore a dataset from start to finish, train and test machine learning models with scikit-learn, and share a model through a web API built with FastAPI. The week ends with a two-day capstone project that uses everything from the course.

## Objectives

By the end of this week you will be able to:

- Create clear line, bar, scatter and distribution charts, and save them as images
- Explore a dataset (EDA) and report the findings in plain sentences
- Explain supervised learning, and train regression and classification models
- Measure models with the right metrics, and avoid overfitting and data leakage
- Build preprocessing and model pipelines, and save trained models
- Serve predictions through a FastAPI endpoint with Pydantic validation
- Answer common Python interview questions and solve timed coding problems

## Schedule

| Day | Topic | Project |
|---|---|---|
| [22](day-22-matplotlib/lesson.md) | Matplotlib | Class Report Chart |
| [23](day-23-seaborn/lesson.md) | Seaborn | What Drives Final Scores |
| [24](day-24-eda-project/lesson.md) | Exploratory data analysis project | Data Job Market Report |
| [25](day-25-scikit-learn-part-1/lesson.md) | scikit-learn, part 1 | House Price Predictor |
| [26](day-26-scikit-learn-part-2/lesson.md) | scikit-learn, part 2 | Premium Listing Classifier |
| [27](day-27-fastapi-pydantic/lesson.md) | FastAPI and Pydantic | Wine Class Prediction API |
| [28](day-28-interview-practice/lesson.md) | Interview practice and debugging | Timed Problem Set |
| [29–30](day-29-30-capstone/lesson.md) | Capstone project | Used Car Price Estimator |

**Setup:** before each session, open the `Learning-Python` folder in VS Code and activate the virtual environment from Day 12: `.venv\Scripts\Activate.ps1` on Windows, `source .venv/bin/activate` on macOS. The terminal prompt then starts with `(.venv)`. This week's data files are in the [`datasets/`](../datasets/) folder.

## Course Completion Criteria

You have completed the course when you can, on your own:

- [ ] load, clean and analyse a dataset with pandas, and explain the findings
- [ ] create charts that answer specific questions about the data
- [ ] train, evaluate and save a scikit-learn model
- [ ] expose the model through a FastAPI endpoint with input validation
- [ ] test your code with `pytest`
- [ ] publish the capstone project on GitHub with a clear README

Start with [Day 22: Data Visualisation with Matplotlib](day-22-matplotlib/lesson.md).
