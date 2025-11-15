import ast
from pathlib import Path

def add_one(input_file): 
    inputPath = Path(f"../inputs/{input_file}")
    if not inputPath.exists():
        print(f"Input path: {inputPath} does not exist")

    #Read the input file
    with open(inputPath, 'r') as f:
        source = f.read()

    #Parse AST tree
    tree = ast.parse(source)

   
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign):
            for node in ast.walk(tree):
                if isinstance(node, ast.Assign):
                    try:
                        if isinstance(node.value, ast.Constant) and isinstance(node.value.value, int):
                            node.value.value += 1
                    except AttributeError:
                        # Ignora nodi senza .value
                        continue


    #Create the new file-text
    output_file = ast.unparse(tree)
    outputPath = Path('../outputs')/f"{Path(input_file).stem}_modified.py"

    with open(outputPath, "w", encoding="utf-8") as f:
        f.write(output_file)


    print(f"✅ File salvato: {outputPath}")
    

add_one('example.py')
   





