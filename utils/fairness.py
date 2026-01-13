def basic_fairness_check(text: str):
    banned_words = ["low background", "poor student", "incapable"]
    for word in banned_words:
        if word in text.lower():
            return False
    return True
