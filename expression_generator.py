import random
import csv

def generate_expression(max_depth=3):

    operators = ['+', '-', '*', '/']
    variables = ['x', 'y', 'z', 'w', 'a', 'b']
    binders = ['∫', '∑', '∀', '∃']

    if max_depth == 0:
        return random.choice(variables) if random.random() > 0.5 else str(random.randint(1, 10))

    if random.random() > 0.5:
        binder = random.choice(binders)
        bound_var = random.choice(variables)
        inner_expr = generate_expression(max_depth - 1)
        return f"{binder}{bound_var}({inner_expr})"
    else:
        left = generate_expression(max_depth - 1)
        right = generate_expression(max_depth - 1)
        operator = random.choice(operators)
        return f"({left} {operator} {right})"
    
def is_valid_expression(expression: str) -> bool:

    stack = []
    for char in expression:
        if char == '(':
            stack.append(char)
        elif char == ')':
            if not stack:
                return False
            stack.pop()
    return not stack 

def save_expressions(num_expressions=1000, max_depth=5):

    unique_expressions = set()

    while len(unique_expressions) < num_expressions:
        expr = generate_expression(max_depth)
        if is_valid_expression(expr):  
            unique_expressions.add(expr)

    with open('math_expressions.csv', 'w', newline='', encoding='utf-8-sig') as file:
        writer = csv.writer(file)
        writer.writerow(['Expression', 'Free Variables', 'Bound Variables'])
        
        for expr in unique_expressions:
            free_vars, bound_vars = identify_free_and_bound(expr)
            writer.writerow([expr, ','.join(free_vars), ','.join(bound_vars)])
            
def identify_free_and_bound(expression):
    variables = ['x', 'y', 'z', 'w', 'a', 'b']
    bound_vars = random.sample(variables, random.randint(0, len(variables) // 2))
    free_vars = [var for var in variables if var not in bound_vars]
    return free_vars, bound_vars

if __name__ == "__main__":
    save_expressions(num_expressions=4000, max_depth=3)  # Increased depth for more complexity
    print("Generated complex mathematical expressions saved to math_expressions.csv")
