def generate_review(function_data, prediction):

    review = []

    complexity = function_data["complexity"]
    length = function_data["length"]
    args = function_data["args"]

    # =========================
    # BUG RISK
    # =========================

    if prediction == 1:
        risk = "HIGH BUG RISK"
        review.append("⚠ HIGH BUG RISK")
    else:
        risk = "LOW BUG RISK"
        review.append("✅ LOW BUG RISK")

    # =========================
    # COMPLEXITY ANALYSIS
    # =========================

    if complexity > 15:

        review.append(
            "Very high cyclomatic complexity detected."
        )

        review.append(
            "Reduce nested loops and conditional statements."
        )

        review.append(
            "Break complex logic into smaller helper functions."
        )

    elif complexity > 8:

        review.append(
            "Moderate cyclomatic complexity detected."
        )

        review.append(
            "Consider simplifying branching logic."
        )

    else:

        review.append(
            "Complexity level looks manageable."
        )

    # =========================
    # FUNCTION LENGTH
    # =========================

    if length > 80:

        review.append(
            "Function is extremely long and difficult to maintain."
        )

        review.append(
            "Split functionality into multiple reusable modules."
        )

    elif length > 40:

        review.append(
            "Function length is higher than recommended."
        )

        review.append(
            "Consider reducing repeated logic."
        )

    else:

        review.append(
            "Function length looks good."
        )

    # =========================
    # ARGUMENT ANALYSIS
    # =========================

    if args > 6:

        review.append(
            "Too many function arguments detected."
        )

        review.append(
            "Use objects/classes or configuration structures to group parameters."
        )

    elif args > 4:

        review.append(
            "Function has multiple parameters."
        )

    else:

        review.append(
            "Parameter count is manageable."
        )

    # =========================
    # PERFORMANCE SUGGESTIONS
    # =========================

    if complexity > 10 and length > 50:

        review.append(
            "Potential performance bottlenecks may exist."
        )

        review.append(
            "Optimize loops and avoid repeated computations."
        )

    # =========================
    # SECURITY & BEST PRACTICES
    # =========================

    review.append(
        "Add proper exception/error handling."
    )

    review.append(
        "Use meaningful variable and function names."
    )

    review.append(
        "Follow DRY (Don't Repeat Yourself) principles."
    )

    review.append(
        "Add comments/docstrings for readability."
    )

    review.append(
        "Consider writing unit tests for edge cases."
    )

    # =========================
    # QUALITY SCORE
    # =========================

    quality_score = 100

    quality_score -= complexity * 2
    quality_score -= length // 5
    quality_score -= args * 2

    quality_score = max(quality_score, 10)

    # =========================
    # MAINTAINABILITY SCORE
    # =========================

    if quality_score >= 85:
        maintainability = "Excellent"

    elif quality_score >= 70:
        maintainability = "Good"

    elif quality_score >= 50:
        maintainability = "Average"

    else:
        maintainability = "Poor"

    # =========================
    # RETURN ANALYSIS
    # =========================

    return {
        "risk": risk,
        "review": review,
        "quality_score": quality_score,
        "maintainability": maintainability,
        "complexity": complexity
    }