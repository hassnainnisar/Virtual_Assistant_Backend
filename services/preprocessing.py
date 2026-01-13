import pandas as pd

def analyze_student(subjects: list):
    df = pd.DataFrame(subjects)

    df["score"] = df["score"].astype(int)

    weak = df[df["score"] < 50]["subject"].tolist()
    average = df[(df["score"] >= 50) & (df["score"] < 75)]["subject"].tolist()
    strong = df[df["score"] >= 75]["subject"].tolist()

    return {
        "weak_subjects": weak,
        "average_subjects": average,
        "strong_subjects": strong,
        "mean_score": round(df["score"].mean(), 2)
    }
