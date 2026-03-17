from flask import Flask, request, jsonify, render_template

from scripts.logic.rag_chain import load_chain

app = Flask(__name__)

# Store chains in memory
chains = {}


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():

    data = request.json

    question = data.get("message")
    course = data.get("course")

    if not question or not course:
        return jsonify({"answer": "Please select a course and ask a question."})

    try:

        # Load chain only once
        if course not in chains:
            print(f"Loading {course} vector database...")
            chains[course] = load_chain(course)

        chain = chains[course]

        result = chain.invoke({"query": question})

        answer = result["result"]

        return jsonify({"answer": answer})

    except Exception as e:
        import traceback
        print("ERROR:", e)
        traceback.print_exc()
        return jsonify({"answer": f"Something went wrong. Error: {e}"})


if __name__ == "__main__":

    print("Starting College Curriculum Chatbot...")

    app.run(debug=True)