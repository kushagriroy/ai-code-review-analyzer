from flask import Flask, render_template_string, request
import joblib
import ast
import re
from radon.complexity import cc_visit

app = Flask(__name__)

model = joblib.load("model.pkl")

# =========================
# LANGUAGE DETECTION
# =========================

def detect_language(code):

    if "public class" in code:
        return "java"

    elif "#include" in code:
        return "cpp"

    elif "printf" in code:
        return "c"

    else:
        return "python"


# =========================
# PYTHON ANALYSIS
# =========================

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


# =========================
# JAVA / C / C++ ANALYSIS
# =========================

def analyze_other_languages(code):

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
            code.count("switch") +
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


# =========================
# MAIN ANALYZER
# =========================

def analyze_code(code):

    language = detect_language(code)

    if language == "python":
        return analyze_python(code)

    else:
        return analyze_other_languages(code)


def convert_to_features(functions):

    features = []

    for func in functions:

        features.append([
            func["complexity"],
            func["length"],
            func["args"]
        ])

    return features


# =========================
# REVIEW ENGINE
# =========================

def generate_review(function_data, prediction):

    review = []

    complexity = function_data["complexity"]
    length = function_data["length"]
    args = function_data["args"]

    # Risk

    if prediction == 1:
        risk = "HIGH BUG RISK"
        review.append("⚠ HIGH BUG RISK")
    else:
        risk = "LOW BUG RISK"
        review.append("✅ LOW BUG RISK")

    # Complexity

    if complexity > 10:

        review.append(
            "High cyclomatic complexity detected."
        )

        review.append(
            "Reduce nested conditions and loops."
        )

    elif complexity > 5:

        review.append(
            "Moderate complexity detected."
        )

    else:

        review.append(
            "Complexity level looks manageable."
        )

    # Function Length

    if length > 50:

        review.append(
            "Function is too long and difficult to maintain."
        )

        review.append(
            "Split the function into smaller reusable functions."
        )

    # Arguments

    if args > 5:

        review.append(
            "Too many arguments detected."
        )

        review.append(
            "Use classes/objects to group parameters."
        )

    # General Suggestions

    review.append(
        "Use meaningful variable names."
    )

    review.append(
        "Add exception handling."
    )

    review.append(
        "Add comments/docstrings."
    )

    review.append(
        "Follow DRY principles."
    )

    # =========================
    # SCORING SYSTEM
    # =========================

    quality_score = 100

    quality_score -= complexity * 2
    quality_score -= length // 5
    quality_score -= args * 2

    quality_score = max(quality_score, 10)

    # Maintainability

    if quality_score >= 80:
        maintainability = "Excellent"

    elif quality_score >= 60:
        maintainability = "Good"

    elif quality_score >= 40:
        maintainability = "Average"

    else:
        maintainability = "Poor"

    return {
        "risk": risk,
        "review": review,
        "quality_score": quality_score,
        "maintainability": maintainability,
        "complexity": complexity
    }


# =========================
# HTML UI
# =========================

HTML = """

<!DOCTYPE html>
<html>

<head>

<title>AI Code Review Analyzer</title>

<style>

*{
    margin:0;
    padding:0;
    box-sizing:border-box;
}

body{

    font-family: Arial;

    background:
    linear-gradient(
        135deg,
        #020617,
        #0f172a,
        #1e293b
    );

    min-height:100vh;

    color:white;

    padding:40px;
}

.container{

    max-width:1400px;
    margin:auto;
}

.title{

    text-align:center;

    font-size:55px;

    font-weight:bold;

    margin-bottom:15px;

    background:
    linear-gradient(
        90deg,
        #38bdf8,
        #818cf8,
        #06b6d4
    );

    -webkit-background-clip:text;
    -webkit-text-fill-color:transparent;
}

.subtitle{

    text-align:center;
    opacity:0.7;
    margin-bottom:40px;
}

.card{

    background:rgba(255,255,255,0.06);

    border-radius:25px;

    padding:30px;

    border:1px solid rgba(255,255,255,0.08);

    backdrop-filter: blur(12px);

    box-shadow:
    0 10px 40px rgba(0,0,0,0.3);
}

.topbar{

    display:flex;

    justify-content:space-between;

    align-items:center;

    margin-bottom:20px;
}

select{

    padding:14px;

    border:none;

    border-radius:12px;

    background:#020617;

    color:white;

    width:220px;
}

textarea{

    width:100%;

    height:380px;

    background:#020617;

    color:#38bdf8;

    border:none;

    outline:none;

    border-radius:20px;

    padding:25px;

    resize:none;

    font-size:15px;

    line-height:1.6;

    font-family:Consolas;
}

button{

    width:100%;

    margin-top:25px;

    padding:18px;

    border:none;

    border-radius:18px;

    background:
    linear-gradient(
        90deg,
        #06b6d4,
        #3b82f6,
        #6366f1
    );

    color:white;

    font-size:18px;

    font-weight:bold;

    cursor:pointer;

    transition:0.3s;
}

button:hover{

    transform:translateY(-3px);
}

.results{

    margin-top:35px;

    display:grid;

    grid-template-columns:1fr 1fr;

    gap:25px;
}

.result-card{

    background:#0f172a;

    padding:25px;

    border-radius:22px;

    border:1px solid rgba(255,255,255,0.08);
}

.function-name{

    font-size:30px;

    color:#38bdf8;

    margin-bottom:15px;
}

.badge{

    display:inline-block;

    padding:10px 18px;

    border-radius:999px;

    margin-bottom:20px;

    font-weight:bold;
}

.low{

    background:#14532d;
    color:#86efac;
}

.high{

    background:#7f1d1d;
    color:#fca5a5;
}

.score-box{

    margin-top:20px;

    background:#020617;

    padding:20px;

    border-radius:18px;
}

.metric{

    margin-bottom:15px;
}

.progress{

    width:100%;

    height:14px;

    background:#1e293b;

    border-radius:999px;

    overflow:hidden;
}

.progress-fill{

    height:100%;

    background:
    linear-gradient(
        90deg,
        #06b6d4,
        #3b82f6
    );
}

li{

    margin-bottom:12px;
    line-height:1.5;
}

.code-card{

    margin-top:35px;
}

.code-preview{

    background:#020617;

    padding:25px;

    border-radius:20px;

    overflow:auto;

    margin-top:20px;
}

pre{

    color:#38bdf8;

    line-height:1.6;
}

.footer{

    text-align:center;

    margin-top:40px;

    opacity:0.6;
}

@media(max-width:900px){

    .results{

        grid-template-columns:1fr;
    }

    .topbar{

        flex-direction:column;
        gap:20px;
    }
}

</style>

</head>

<body>

<div class="container">

<div class="title">
🚀 AI Code Review Analyzer
</div>

<div class="subtitle">
Python • Java • C • C++ Static Analysis
</div>

<div class="card">

<form method="POST">

<div class="topbar">

<h2>
Paste Your Code
</h2>

<select>

<option>Python</option>
<option>Java</option>
<option>C</option>
<option>C++</option>

</select>

</div>

<textarea
name="code"
placeholder="Paste your code here..."
>{{ code }}</textarea>

<button type="submit">
⚡ Analyze Code
</button>

</form>

</div>

{% if results %}

<div class="results">

{% for result in results %}

<div class="result-card">

<div class="function-name">
{{ result.name }}
</div>

{% if "HIGH" in result.risk %}

<div class="badge high">
⚠ HIGH BUG RISK
</div>

{% else %}

<div class="badge low">
✅ LOW BUG RISK
</div>

{% endif %}

<ul>

{% for r in result.review[1:] %}

<li>{{ r }}</li>

{% endfor %}

</ul>

<div class="score-box">

<div class="metric">
<h3>
Code Quality Score:
{{ result.quality_score }}/100
</h3>

<div class="progress">

<div
class="progress-fill"
style="width:{{ result.quality_score }}%">
</div>

</div>

</div>

<div class="metric">
<h3>
Maintainability:
{{ result.maintainability }}
</h3>
</div>

<div class="metric">
<h3>
Complexity:
{{ result.complexity }}
</h3>
</div>

</div>

</div>

{% endfor %}

</div>

<div class="card code-card">

<h2>
📄 Submitted Code
</h2>

<div class="code-preview">

<pre>{{ code }}</pre>

</div>

</div>

{% endif %}

<div class="footer">

Built using Flask • AST • Machine Learning • Random Forest • AI Pipeline

</div>

</div>

</body>
</html>

"""


# =========================
# ROUTE
# =========================

@app.route("/", methods=["GET", "POST"])
def home():

    results = []
    code = ""

    if request.method == "POST":

        code = request.form["code"]

        functions = analyze_code(code)

        features = convert_to_features(functions)

        for i in range(len(functions)):

            prediction = model.predict([features[i]])[0]

            analysis = generate_review(
                functions[i],
                prediction
            )

            results.append({
                "name": functions[i]["name"],
                "risk": analysis["risk"],
                "review": analysis["review"],
                "quality_score": analysis["quality_score"],
                "maintainability": analysis["maintainability"],
                "complexity": analysis["complexity"]
            })

    return render_template_string(
        HTML,
        results=results,
        code=code
    )


# =========================
# RUN
# =========================

if __name__ == "__main__":
    app.run(debug=True)