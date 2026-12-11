
from flask import Flask, render_template, request, jsonify

from modules.trie import Trie
from modules.max_heap import MaxHeap
from modules.history import SearchHistory

app = Flask(__name__)

# Initialize data structures
trie = Trie()
heap = MaxHeap()
history = SearchHistory()


# Sample word dataset
words = [
    ("apple", 120),
    ("application", 95),
    ("apply", 80),
    ("appreciate", 60),
    ("app", 150),
    ("banana", 110),
    ("band", 75),
    ("basketball", 90),
    ("beautiful", 100),
    ("beauty", 85),
    ("computer", 200),
    ("computing", 90),
    ("company", 130),
    ("coding", 180),
    ("code", 220),
    ("developer", 140),
    ("development", 160),
    ("design", 125),
    ("database", 115),
    ("data", 250),
    ("education", 105),
    ("engineer", 90),
    ("entertainment", 75),
    ("football", 170),
    ("flower", 80),
    ("friend", 150),
    ("gaming", 190),
    ("google", 210),
    ("graphics", 95),
    ("history", 70),
    ("internet", 230),
    ("javascript", 160),
    ("machine", 100),
    ("learning", 180),
    ("machine learning", 140),
    ("mobile", 130),
    ("music", 175),
    ("network", 110),
    ("python", 240),
    ("programming", 260),
    ("project", 190),
    ("science", 200),
    ("security", 145),
    ("software", 220),
    ("student", 155),
    ("technology", 280),
    ("university", 115),
    ("website", 165),
    ("world", 100),
    ("writing", 90)
]


# Insert dataset into Trie
for word, frequency in words:
    trie.insert(word, frequency)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/suggest")
def suggest():
    prefix = request.args.get("q", "").strip().lower()
    user_id = request.args.get("user_id", "guest-1")

    if not prefix:
        return jsonify({
            "suggestions": [],
            "count": 0
        })

    # Search matching words in Trie
    matches = trie.search_prefix(prefix)

    ranked_items = []

    for item in matches:
        word = item["word"]
        frequency = item["frequency"]

        boost = history.get_personalized_score(
            user_id, word
        )

        score = frequency + boost
        ranked_items.append((score, word))

    # Get top 5 using Max Heap
    top_results = heap.get_top_k(ranked_items, 5)

    suggestions = [
        {
            "word": word,
            "score": score
        }
        for score, word in top_results
    ]

    return jsonify({
        "suggestions": suggestions,
        "count": len(suggestions),
        "prefix": prefix
    })


@app.route("/api/select", methods=["POST"])
def select_word():
    data = request.get_json(silent=True) or {}

    user_id = data.get("user_id", "guest-1")
    word = data.get("word", "").strip().lower()

    if not word:
        return jsonify({"error": "Word is required"}), 400

    history.add_search(user_id, word)

    return jsonify({
        "message": "Search history updated",
        "history": history.get_history(user_id)
    })


@app.route("/api/history")
def get_history():
    user_id = request.args.get("user_id", "guest-1")

    return jsonify({
        "history": history.get_history(user_id)
    })


if __name__ == "__main__":
    app.run(debug=True)
