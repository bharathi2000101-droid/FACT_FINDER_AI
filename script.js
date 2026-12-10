
async function askQuestion() {

    const questionInput = document.getElementById("question");
    const askButton = document.getElementById("askButton");
    const loading = document.getElementById("loading");
    const answerSection = document.getElementById("answerSection");
    const answer = document.getElementById("answer");
    const sources = document.getElementById("sources");
    const error = document.getElementById("error");

    const question = questionInput.value.trim();

    // Validate question
    if (!question) {
        error.textContent = "Please enter a question.";
        answerSection.classList.add("hidden");
        return;
    }

    // Reset previous results
    error.textContent = "";
    answer.textContent = "";
    sources.innerHTML = "";

    answerSection.classList.add("hidden");
    loading.classList.remove("hidden");
    askButton.disabled = true;
    askButton.textContent = "Please wait...";

    try {

        const response = await fetch("/ask", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                question: question
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(
                data.error || "Something went wrong."
            );
        }

        // Display AI answer
        answer.textContent = data.answer;

        // Display retrieved sources
        if (data.sources && data.sources.length > 0) {

            data.sources.forEach(source => {

                const card = document.createElement("div");

                card.className = "source-card";

                const filename = document.createElement("strong");
                filename.textContent = "File: " + source.filename;

                const score = document.createElement("p");
                score.textContent =
                    "Similarity: " + source.similarity;

                const content = document.createElement("p");
                content.textContent = source.content;

                card.appendChild(filename);
                card.appendChild(score);
                card.appendChild(content);

                sources.appendChild(card);

            });

        } else {

            sources.textContent = "No sources available.";

        }

        answerSection.classList.remove("hidden");

    } catch (err) {

        error.textContent = err.message;

    } finally {

        loading.classList.add("hidden");
        askButton.disabled = false;
        askButton.textContent = "Ask AI";

    }
}


// Allow Enter key to submit
document.getElementById("question").addEventListener(
    "keydown",
    function(event) {

        if (event.key === "Enter" && !event.shiftKey) {

            event.preventDefault();
            askQuestion();

        }

    }
);
