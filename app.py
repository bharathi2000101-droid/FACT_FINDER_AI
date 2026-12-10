
from flask import Flask, render_template, request, jsonify

from rag_pipeline import (
    initialize_knowledge,
    answer_question
)

app = Flask(__name__)

print("\n================================")
print("       AI FACT FINDER")
print("================================")

try:
    indexed_documents = initialize_knowledge()
    knowledge_error = None

    print("AI FactFinder is ready!")

except Exception as error:
    indexed_documents = []
    knowledge_error = str(error)

    print("Knowledge loading error:", error)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/ask", methods=["POST"])
def ask_question():

    if knowledge_error:
        return jsonify({
            "error": knowledge_error
        }), 500

    data = request.get_json(silent=True) or {}

    question = data.get("question", "").strip()

    if not question:
        return jsonify({
            "error": "Please enter a question."
        }), 400

    try:

        result = answer_question(
            question,
            indexed_documents
        )

        return jsonify(result)

    except Exception as error:

        app.logger.exception(
            "Question processing failed"
        )

        return jsonify({
            "error": str(error)
        }), 500


if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
