const form = document.getElementById("searchForm");
const result = document.getElementById("result");

form.addEventListener("submit", async function(event) {
    event.preventDefault();

    const word = document.getElementById("word").value.trim();

    if (!word) {
        result.textContent = "Please enter a word";
        result.className = "error";
        return;
    }

    try {
        const response = await fetch(
            "/synonym?word=" + encodeURIComponent(word)
        );

        const data = await response.json();

        if (response.ok) {
            result.textContent = "Synonym: " + data.synonym;
            result.className = "success";
        } else {
            result.textContent = data.error;
            result.className = "error";
        }
    } catch (error) {
        result.textContent = "Server connection failed";
        result.className = "error";
    }
});