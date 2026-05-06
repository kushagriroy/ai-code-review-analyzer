import ast
import re

from radon.complexity import cc_visit


def detect_language(code):

    if "public class" in code:
        return "java"

    elif "#include" in code:
        return "cpp"

    else:
        return "python"


def analyze_python(code):

    tree = ast.parse(code)

    functions = []

    for node in ast.walk(tree):

        if isinstance(node, ast.FunctionDef):

            name = node.name

            args = len(node.args.args)

            start = node.lineno

            end = max(
                [n.lineno for n in ast.walk(node)
                 if hasattr(n, "lineno")],
                default=start
            )

            length = end - start + 1

            complexity = 1

            try:

                result = cc_visit(ast.unparse(node))

                if result:
                    complexity = result[0].complexity

            except:
                pass

            functions.append({
                "name": name,
                "args": args,
                "length": length,
                "complexity": complexity
            })

    return functions


def analyze_java_cpp(code):

    functions = []

    pattern = r'(?:int|void|float|double|String|char|bool)\s+(\w+)\s*\((.*?)\)'

    matches = re.finditer(pattern, code)

    for match in matches:

        name = match.group(1)

        args_text = match.group(2)

        args = 0 if args_text.strip() == "" else len(args_text.split(","))

        complexity = (
            code.count("if") +
            code.count("for") +
            code.count("while") +
            1
        )

        length = len(code.splitlines())

        functions.append({
            "name": name,
            "args": args,
            "length": length,
            "complexity": complexity
        })

    return functions


def analyze_code(code):

    language = detect_language(code)

    if language == "python":
        return analyze_python(code)

    else:
        return analyze_java_cpp(code)


def convert_to_features(functions):

    features = []

    for func in functions:

        features.append([
            func["complexity"],
            func["length"],
            func["args"]
        ])

    return features