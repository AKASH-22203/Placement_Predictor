def get_suggestions(data):
    suggestions = []

    if data["technical"] < 75:
        suggestions.append("Improve DSA and coding skills")

    if data["projects"] < 2:
        suggestions.append("Work on 2-3 real-world projects")

    if data["communication"] < 70:
        suggestions.append("Practice communication and mock interviews")

    if data["aptitude"] < 70:
        suggestions.append("Improve aptitude and logical reasoning")

    return suggestions