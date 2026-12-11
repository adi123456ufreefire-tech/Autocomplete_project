
const searchInput = document.getElementById("searchInput");
const suggestionBox = document.getElementById("suggestionBox");
const historyBox = document.getElementById("historyBox");

const userId = "student-001";

let debounceTimer;

searchInput.addEventListener("input", function () {

    clearTimeout(debounceTimer);

    const query = searchInput.value.trim();

    if (!query) {
        suggestionBox.innerHTML = "";
        return;
    }

    debounceTimer = setTimeout(() => {
        getSuggestions(query);
    }, 100);

});


async function getSuggestions(query) {

    suggestionBox.innerHTML =
        '<div class="empty-message">Searching...</div>';

    try {

        const response = await fetch(
            `/api/suggest?q=${encodeURIComponent(query)}&user_id=${encodeURIComponent(userId)}`
        );

        const data = await response.json();

        suggestionBox.innerHTML = "";

        if (data.suggestions.length === 0) {

            suggestionBox.innerHTML =
                '<div class="empty-message">No matching words found.</div>';

            return;
        }

        data.suggestions.forEach((item, index) => {

            const div = document.createElement("div");

            div.className = "suggestion-item";

            const word = document.createElement("strong");
            word.textContent = `${index + 1}. ${item.word}`;

            const score = document.createElement("span");
            score.textContent = `Score: ${item.score}`;

            div.appendChild(word);
            div.appendChild(score);

            div.addEventListener("click", () => {
                selectWord(item.word);
            });

            suggestionBox.appendChild(div);

        });

    } catch (error) {

        suggestionBox.innerHTML =
            '<div class="empty-message">Unable to connect to the server.</div>';

        console.error(error);
    }
}


async function selectWord(word) {

    searchInput.value = word;
    suggestionBox.innerHTML = "";

    try {

        const response = await fetch("/api/select", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                user_id: userId,
                word: word
            })

        });

        if (!response.ok) {
            throw new Error("Unable to save search");
        }

        loadHistory();

    } catch (error) {
        console.error(error);
    }
}


async function loadHistory() {

    try {

        const response = await fetch(
            `/api/history?user_id=${encodeURIComponent(userId)}`
        );

        const data = await response.json();

        historyBox.innerHTML = "";

        if (data.history.length === 0) {

            historyBox.textContent = "No recent searches yet.";
            return;
        }

        data.history.forEach(word => {

            const tag = document.createElement("span");

            tag.className = "history-tag";
            tag.textContent = word;

            historyBox.appendChild(tag);

        });

    } catch (error) {
        console.error(error);
    }
}


// Load recent history when page opens
loadHistory();
