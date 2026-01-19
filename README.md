# AST-Based Math Expression Classification

This project uses Abstract Syntax Trees (ASTs) to classify whether variables in mathematical expressions are free or bound. Built as a course project for ECE 598.

## What it does

The classifier parses math expressions into ASTs and extracts structural features to determine variable roles. The model achieved around 90% accuracy using features like:
- Quantifier scope (how far a quantifier reaches)
- Nesting depth of expressions
- Variable context within the AST

The code is organized as a pipeline that can be run end-to-end or in individual steps.

## Files

- `ast_parser.py` - Parses math expressions into AST structures
- `expression_generator.py` - Generates synthetic math expressions for training
- `feature_extraction.py` - Extracts features from ASTs
- `train_model.py` - Trains and evaluates the classifier
- `run_pipeline.py` - Runs the entire pipeline
- `math_expressions.csv` - Dataset of generated expressions
- `features.csv` - Extracted features used for training

## Tech Stack

Python, Scikit-learn, Pandas, NumPy

## How to Run

Run everything at once:
```bash
python run_pipeline.py
```

Or run individual steps:
```bash
python expression_generator.py  # Generate data
python feature_extraction.py    # Extract features
python train_model.py          # Train model
```

## Setup

```bash
pip install -r requirements.txt
```

## Results

Got ~90% accuracy on classifying free vs bound variables. The model works well across different types of math expressions.
