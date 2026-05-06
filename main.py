import joblib

from parser import analyze_code, convert_to_features
from llm_pipeline import generate_review


model = joblib.load("model.pkl")


code = """

def add(a, b):
    return a + b


def complex_func(a,b,c,d,e,f,g,h):

    total = 0

    for i in range(100):

        if i % 2 == 0:

            if i > 50:

                total += i

    return total
"""


functions = analyze_code(code)

features = convert_to_features(functions)


for i in range(len(functions)):

    prediction = model.predict([features[i]])[0]

    review = generate_review(functions[i], prediction)

    print("\n===================")
    print("Function:", functions[i]["name"])
    print("Prediction:", prediction)

    for r in review:
        print("-", r)