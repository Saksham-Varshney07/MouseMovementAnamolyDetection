import os
import ast
import re

def strip_python_comments(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        source = f.read()
    try:
        parsed = ast.parse(source)
        clean_source = ast.unparse(parsed)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(clean_source)
        print(f"Stripped comments from {filepath} using AST.")
    except Exception as e:
        print(f"Failed to strip {filepath}: {e}")

def strip_html_comments(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        source = f.read()
    # Strip HTML comments
    source = re.sub(r'<!--.*?-->', '', source, flags=re.DOTALL)
    # Basic JS single line comment stripping inside script tags (naive approach)
    # It removes lines that only contain comments to avoid breaking URLs (like http://)
    lines = source.split('\n')
    clean_lines = []
    for line in lines:
        if re.match(r'^\s*//', line):
            continue
        clean_lines.append(line)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write('\n'.join(clean_lines))
    print(f"Stripped HTML/JS line comments from {filepath}.")

files = [
    "compare_models.py",
    "generate_bot_data.py",
    "robust_train_model.py",
    os.path.join("web_app", "app.py"),
    "data_collector.html",
    os.path.join("web_app", "templates", "index.html")
]

for file in files:
    if os.path.exists(file):
        if file.endswith('.py'):
            strip_python_comments(file)
        elif file.endswith('.html'):
            strip_html_comments(file)
