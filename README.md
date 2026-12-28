# 🐍 python-basic

> **Learning Python. Building stuff. Breaking stuff. Fixing it. Repeat.**

This repo is my **Python fundamentals → GenAI engineering** playground.

I'm using it to practice Python, solve problems, experiment with code, and build the foundation I need for working with **LLMs, RAG, AI agents, automation, and GenAI apps**.

No perfection.
No pretending everything works on the first try.

Just **code, mistakes, debugging & progress.** 🚀

---

## 🧠 What's inside?

```text
python-basic/
│
├── basics/           # Python syntax and core concepts
├── data-structures/  # Lists, tuples, sets, dictionaries, and more
├── functions/        # Functions, decorators, and generators
├── oop/              # Object-oriented programming
├── problems/         # Coding challenges and practice
├── numpy/            # Numerical computing exercises
├── pandas/           # DataFrames, cleaning, analysis, and preparation
├── matplotlib/       # Charts, plots, and visualization projects
├── seaborn/          # Statistical data visualization
├── ML/               # Machine learning notebooks and datasets
├── sql/              # SQL queries, analytics, and database practice
├── web/              # Web development exercises
├── web_scraping/     # Scraping practice
├── projects/         # Small applications and projects
└── app.py            # Local browser interface for exploring Python files
```

### A good place to start

1. Work through `basics/`, then `data-structures/` and `functions/`.
2. Explore `numpy/` and `pandas/` for data work.
3. Browse `matplotlib/`, `seaborn/`, and `ML/` for visualization and machine learning practice.
4. Use `sql/` for query and analytics exercises.
5. Run `python3 app.py` to browse the lessons in a local interface.

The folders are organized by topic, so you can jump to the area you are currently studying.

## 🤖 Machine learning projects

Alongside algorithm practice, `ML/` contains end-to-end analysis notebooks and their datasets:

### SmartCart customer clustering

`ML/SmartCart_clustering_system.ipynb` explores customer segmentation with a K-means workflow. It covers missing-value handling, feature engineering, outlier review, scaling, visualizations, and choosing a cluster count with the elbow method and silhouette score. The cluster summaries compare spending, income, household structure, purchase channels, and campaign response. The supporting customer data is in `ML/smartcart_customers.csv`, and `ML/SmartCart Clustering System.pdf` contains the project report.

### Ecommerce Shopper Profiling Pipeline

`ML/mini_projects/Ecommerce Shopper Profiling Pipeline/ecommerce_shopper_profiling_pipeline.ipynb` is a mini project that applies a customer profiling and clustering workflow to ecommerce shopper data. It includes preprocessing, feature engineering, exploratory analysis, cluster selection, and interpretation of shopper segments. Its source data is `ecommerce_customers.csv` in the same folder.

### Other ML practice

The rest of `ML/` includes clustering and anomaly-detection notebooks, supervised-learning exercises, scratch implementations, and datasets. See [`ML/supervised_learning/README.md`](ML/supervised_learning/README.md) for a guide to that section.

To explore a notebook, install Jupyter and the libraries it imports (commonly pandas, NumPy, scikit-learn, and matplotlib), then open it with Jupyter Notebook or JupyterLab from the repository root:

```bash
jupyter notebook
```

---

## ⚡ What I'm learning

* 🐍 Python fundamentals
* 🔢 Variables & data types
* ➕ Operators & expressions
* 🔀 Conditionals
* 🔁 Loops
* 📦 Lists, tuples, sets & dictionaries
* 🧩 Functions
* 📂 File handling
* ⚠️ Exception handling
* 📦 Modules & packages
* 🧠 Object-Oriented Programming
* 🧪 Problem solving
* 🔗 APIs & JSON
* ⚙️ Python for automation
* 🤖 Python for GenAI

---

## 🎯 Why this repo exists

Python isn't the final destination.

It's a **tool** I'm getting comfortable with before going deeper into GenAI.

```text
Python
   ↓
Machine Learning
   ↓
LLMs
   ↓
RAG
   ↓
AI Agents
   ↓
AI Engineering
```

The goal isn't to memorize Python.

The goal is to be able to **use Python to build things.**

---

## 🛠️ Setup

You'll need **Python 3** installed on your machine.

### Open the study interface

Start the local browser UI from the repository root:

```bash
python3 app.py
```

Then open [http://127.0.0.1:8000](http://127.0.0.1:8000). The interface reads your Python files directly from this repository. Bookmarks and explored lessons are saved in your browser on this device.

### 1. Clone the repo

```bash
git clone https://github.com/jahidprog/python-basic.git
cd python-basic
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

**macOS / Linux**

```bash
source .venv/bin/activate
```

**Windows**

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

If the project has a `requirements.txt`:

```bash
pip install -r requirements.txt
```

Or install a package directly:

```bash
pip install <package-name>
```

### 5. Run Python

```bash
python main.py
```

### 6. Deactivate when you're done

```bash
deactivate
```

---

## 🚀 Progress

This repository is a living record of my progress.

| Stage            | Status         |
| ---------------- | -------------- |
| Python basics    | 🟢 Learning    |
| Data structures  | 🟢 Learning    |
| Functions        | 🟢 Learning    |
| OOP              | 🟢 In progress |
| Problem solving  | 🟢 In progress |

> **One concept at a time. One commit at a time.**

---

## 💻 The workflow

```text
Learn
  ↓
Code
  ↓
Break
  ↓
Debug
  ↓
Understand
  ↓
Build
  ↓
Repeat 🔁
```

I don't want to just watch tutorials.

For every concept:

**Learn it → write it → break it → fix it → use it somewhere.**

---

## 📈 What you'll find here

This repo isn't meant to be a polished Python library.

You'll probably find:

```text
✅ Clean code
✅ Beginner experiments
✅ Coding problems
✅ Random ideas
✅ Bugs
✅ Debugging attempts
✅ "Why isn't this working?" moments
✅ Small projects
```

And that's okay.

This repo is about **progress, not perfection.**

---

## 📌 Note to future me

Don't keep restarting.

Don't keep switching stacks.

Don't wait until everything is perfect.

Don't spend forever learning without building.

**Keep coding. Keep building. Keep moving.**

---

## 🌱 The bigger goal

```text
Python → AI/ML → Projects 
```

This repository is just the beginning.

### 🐍 Python today.

### 🤖 GenAI tomorrow.

### 🚀 Build something real.

---

### 📅 Started: 2026

### 🎯 AI Engineer

**One commit at a time.**
