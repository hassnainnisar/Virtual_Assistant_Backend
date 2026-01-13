from flask import Flask, request, jsonify
from flask_cors import CORS

from dotenv import load_dotenv
load_dotenv()   # MUST be before any Gemini import


from utils.prompt_builder import build_prompt
from services.preprocessing import analyze_student
from services.gemini_service import generate_study_plan
from utils.fairness import basic_fairness_check

app = Flask(__name__)
CORS(app)

@app.route("/generate-plan", methods=["POST"])
def generate_plan():
    data = request.json

    student = data["student"]
    subjects = data["subjects"]

    analysis = analyze_student(subjects)
    prompt = build_prompt(student, analysis)

    plan = generate_study_plan(prompt)

    if not basic_fairness_check(plan):
        return jsonify({"error": "Generated content failed fairness check"}), 400

    return jsonify({
        "study_plan": plan,
        "analysis": analysis
    })

if __name__ == "__main__":
    app.run(
            host="0.0.0.0",
            port=5000,
            debug=True
        )


# # app.py
# from flask import Flask, request, jsonify
# from services.gemini_service import generate_study_plan  # Assuming you have a function in gemini_service.py
#
# app = Flask(__name__)
#
#
# @app.route("/generate-plan", methods=["POST"])
# def generate_plan():
#     try:
#         data = request.get_json()  # Get JSON data from the request
#         prompt = data.get("prompt", "")  # Assuming prompt is passed in the request body
#
#         # Generate study plan using the gemini_service
#         result = generate_study_plan(prompt)
#
#         return jsonify({"study_plan": result}), 200
#
#     except Exception as e:
#         return jsonify({"error": str(e)}), 500
#
#
# if __name__ == "__main__":
#     app.run(host="0.0.0.0", port=5000, debug=True)
