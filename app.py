from flask import Flask, render_template, request

app = Flask(__name__)

# Predefined topic database
topics = {
    "python": {
        "explanation": "Python is a high-level, interpreted programming language widely used for web development, AI, data science, and more.",
        "questions": [
            "What is Python?",
            "Explain different data types in Python.",
            "What is a Python function?",
            "Explain Python list and tuple.",
            "What is Python OOP?"
        ],
        "summary": "Python is an easy-to-learn programming language with dynamic typing and object-oriented features."
    },
    "cloud computing": {
        "explanation": "Cloud Computing delivers computing services over the Internet, enabling on-demand access to servers, storage, and software.",
        "questions": [
            "What is Cloud Computing?",
            "What are the advantages of Cloud Computing?",
            "Explain IaaS.",
            "Explain PaaS.",
            "What is SaaS?"
        ],
        "summary": "Cloud Computing provides scalable and flexible computing resources without owning infrastructure."
    }
}

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    if request.method == "POST":
        user_text = request.form["text"].lower()

        # Check for summary keyword
        if "summary" in user_text:
            found = False
            for topic in topics:
                if topic in user_text:
                    result = topics[topic]["summary"]
                    found = True
                    break
            if not found:
                result = "Summary not available. Try Python or Cloud Computing."

        # Check for generate questions
        elif "generate questions" in user_text or "questions" in user_text:
            found = False
            for topic in topics:
                if topic in user_text:
                    result = "\n".join(topics[topic]["questions"])
                    found = True
                    break
            if not found:
                result = "Please specify the topic (Python or Cloud Computing) for questions."

        # Check for normal explanation
        else:
            found = False
            for topic in topics:
                if topic in user_text:
                    result = topics[topic]["explanation"]
                    found = True
                    break
            if not found:
                result = (
                    "AI Smart Study Assistant is analyzing your question... "
                    "Try asking about Python, Cloud Computing, generate questions, or summary."
                )

        # Predefined knowledge example
        if "cm of up" in user_text or "chief minister of up" in user_text:
            result = "The Chief Minister of Uttar Pradesh is Yogi Adityanath."

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)
