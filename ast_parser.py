import ast
import re
import logging
from graphviz import Digraph
import csv

# Configure logging for error reporting
logging.basicConfig(filename="parser_errors.log", level=logging.ERROR)

def is_valid_expression(expression: str) -> bool:
    stack = []
    for char in expression:
        if char == '(':
            stack.append(char)
        elif char == ')':
            if not stack:
                return False
            stack.pop()
    return not stack  # Stack should be empty if parentheses are balanced

def parse_expression(expression: str) -> (ast.AST, str):
    replacements = {
        '∫': 'integrate',
        '∑': 'summation',
        '∀': 'forall',
        '∃': 'exists',
    }

    original_expression = expression
    transformed_expression = expression

    for symbol, replacement in replacements.items():
        transformed_expression = re.sub(
            rf'{symbol}([a-zA-Z0-9_]+)\(', rf'{replacement}(\1, ', transformed_expression
        )

    if not is_valid_expression(transformed_expression):
        logging.error(f"Malformed expression (unbalanced parentheses): {original_expression}")
        return None, original_expression

    try:
        ast_tree = ast.parse(transformed_expression, mode='eval')
        return ast_tree, original_expression
    except SyntaxError as e:
        logging.error(f"Error parsing expression: {transformed_expression}")
        logging.error(f"SyntaxError: {e}")
        return None, original_expression


def validate_nested_quantifiers(expression: str) -> str:
    expression = re.sub(r'forall\(([^,]+),\s*forall\(([^,]+),', r'forall(\1, ', expression)
    expression = re.sub(r'exists\(([^,]+),\s*exists\(([^,]+),', r'exists(\1, ', expression)
    
    expression = re.sub(r'(summation|integrate|forall|exists)\(([a-zA-Z0-9_]+),\s*\(([^)]+)\)\)',
                        r'\1(\2, \3)', expression)
    return expression



def visualize_ast_graph(ast_tree: ast.AST, filename: str = 'ast_visualization'):
    dot = Digraph(comment='AST Visualization')
    
    def add_node(node, parent=None):
        node_id = str(id(node))
        label = type(node).__name__
        if isinstance(node, ast.Name):
            label += f"\n{node.id}"
        elif isinstance(node, ast.Num):
            label += f"\n{node.n}"
        dot.node(node_id, label)
        
        if parent:
            dot.edge(str(id(parent)), node_id)
        
        for child in ast.iter_child_nodes(node):
            add_node(child, node)
    
    add_node(ast_tree)
    dot.render(filename, view=True, format='png')

def extract_features(ast_tree: ast.AST):
    features = {}
    quantifier_map = {'forall': '∀', 'exists': '∃', 'integrate': '∫', 'summation': '∑'}
    bound_variables = set()  # Track variables declared as bound

    def traverse(node, depth=0, quantifier=None, parent_operator=None):
        if isinstance(node, ast.Name):  # Variable nodes
            variable_type = 'bound' if node.id in bound_variables else 'free'
            if node.id not in features:
                features[node.id] = {
                    'depth': depth,
                    'quantifier': quantifier,
                    'surrounding_operator': parent_operator,
                    'variable_type': variable_type,
                }
            else:
                features[node.id]['depth'] = min(features[node.id]['depth'], depth)
                if quantifier:
                    features[node.id]['quantifier'] = quantifier
                if parent_operator:
                    features[node.id]['surrounding_operator'] = parent_operator
      
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):  # Quantifier nodes
            if node.func.id in quantifier_map:
                current_quantifier = quantifier_map[node.func.id]
                if len(node.args) > 0 and isinstance(node.args[0], ast.Name):
                    bound_variables.add(node.args[0].id)
                for arg in node.args:
                    traverse(arg, depth + 1, current_quantifier, parent_operator=None)
        elif isinstance(node, ast.BinOp):  # Operator nodes
            operator_type = type(node.op).__name__ 
            traverse(node.left, depth + 1, quantifier, operator_type)
            traverse(node.right, depth + 1, quantifier, operator_type)
        else:
            # General traversal for other nodes
            for child in ast.iter_child_nodes(node):
                traverse(child, depth + 1, quantifier, parent_operator)

    traverse(ast_tree.body)
    return features

def reverse_transformation(expression: str) -> str:

    reverse_replacements = {
        'forall': '∀',
        'exists': '∃',
        'integrate': '∫',
        'summation': '∑',
    }

    # Reverse the transformation for quantifiers
    for func, symbol in reverse_replacements.items():
        expression = re.sub(rf'{func}\(([^,]+),', rf'{symbol}\1(', expression)

    return expression

def process_csv(input_file='math_expressions.csv', output_file='features.csv'):

    with open(input_file, newline='', encoding='utf-8') as csvfile:
        reader = csv.reader(csvfile)
        header = next(reader)  # Skip header row

        with open(output_file, 'w', newline='', encoding='utf-8-sig') as outfile:
            writer = csv.writer(outfile)
            writer.writerow(['Expression', 'Variable', 'Depth', 'Quantifier', 'SurroundingOperator', 'VariableType'])

            for row in reader:
                expression = row[0]
                
                ast_tree, original_expression = parse_expression(expression)

                if ast_tree:
                    features = extract_features(ast_tree)
                    
                    original_expression_reverted = reverse_transformation(expression)

                    for var, attrs in features.items():
                        writer.writerow([
                            original_expression_reverted, var, attrs['depth'],
                            attrs.get('quantifier'), attrs.get('surrounding_operator'),
                            attrs.get('variable_type')
                        ])
            print("Extracted Features saved to features.csv")
if __name__ == "__main__":
    process_csv()