import subprocess

def run_expression_generator():
    print("Generating expressions...")
    subprocess.run(["python3", "expression_generator.py"])

def run_ast_parser():
    print("Parsing expressions and extracting features...")
    subprocess.run(["python3", "ast_parser.py"])

def run_train_model():
    print("Training models...")
    subprocess.run(["python3", "train_model.py"])

if __name__ == "__main__":
    run_expression_generator()
    run_ast_parser()
    run_train_model()