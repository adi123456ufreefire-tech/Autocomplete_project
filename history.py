
class SearchHistory:
    def __init__(self):
        # Hash Map: user_id -> recent searches
        self.user_history = {}

    def add_search(self, user_id, word):
        word = word.lower().strip()

        if not word:
            return

        if user_id not in self.user_history:
            self.user_history[user_id] = []

        history = self.user_history[user_id]

        if word in history:
            history.remove(word)

        history.insert(0, word)

        # Store only the latest 10 searches
        self.user_history[user_id] = history[:10]

    def get_history(self, user_id):
        return self.user_history.get(user_id, [])

    def get_personalized_score(self, user_id, word):
        history = self.get_history(user_id)

        if word in history:
            position = history.index(word)
            return max(1, 20 - position * 2)

        return 0
