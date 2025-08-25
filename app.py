from flask import Flask, request, jsonify
from transformers import pipeline

app = Flask(__name__)

# Load DistilBERT
qa_pipeline = pipeline("question-answering", model="distilbert-base-uncased-distilled-squad")

context = """
INFO-BOT is an AI chatbot built with React and Flask. It helps users with technical questions, coding help, and general information.
"""

@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()
    question = data.get("question", "")
    
    if not question:
        return jsonify({"error": "No question provided"}), 400

    response = qa_pipeline(question=question, context=context)
    return jsonify({"answer": response["answer"]})

if __name__ == "__main__":
    app.run(debug=True)
