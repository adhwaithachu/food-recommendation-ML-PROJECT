const categoryColors = {
    fruits: "#b9fbc0",
    vegetables: "#d0f4de",
    protein: "#a0c4ff",
    carbs: "#ffeb99",
    junk: "#ffadad",
    beverages: "#cdb4db",
    breakfast: "#ffd6a5",
    meals: "#ffcb77",
    low_calorie: "#b5ead7",
    high_fat: "#ff9aa2"
};

const searchInput = document.getElementById("searchInput");
const searchBtn = document.getElementById("searchBtn");

searchBtn.addEventListener("click", searchFood);
searchInput.addEventListener("keyup", function(event) {
    if (event.key === "Enter") searchFood();
});

function searchFood() {
    const query = searchInput.value.trim().toLowerCase();
    const resultsDiv = document.getElementById("results");
    const inventor = document.getElementById("inventorSection");

    resultsDiv.innerHTML = "";
    inventor.classList.add("hidden");

    // INVENTOR SEARCH
    if (query === "inventor") {
        inventor.classList.remove("hidden");
        return;
    }

    fetch(`http://127.0.0.1:5000/search?query=${query}`)
        .then(res => res.json())
        .then(data => {
            if (data.length === 0) {
                resultsDiv.innerHTML = "<p>No results found</p>";
                return;
            }

            data.forEach(food => {
                const card = document.createElement("div");
                card.className = "food-card";
                card.style.backgroundColor = categoryColors[food.category] || "#ffffff";

                card.innerHTML = `
                    <h3>${food.name}</h3>
                    <p><b>Category:</b> ${food.category}</p>
                    <p>🔥 Calories: ${food.calories}</p>
                    <p>💪 Protein: ${food.protein} g</p>
                    <p>🧈 Fat: ${food.fat} g</p>
                    <p>🍞 Carbs: ${food.carbs} g</p>
                `;
                resultsDiv.appendChild(card);
            });
        });
}

function goalSearch(goal) {
    fetch(`http://127.0.0.1:5000/search?goal=${goal}`)
        .then(res => res.json())
        .then(data => {
            const resultsDiv = document.getElementById("results");
            resultsDiv.innerHTML = "";

            if (data.length === 0) {
                resultsDiv.innerHTML = "<p>No results found</p>";
                return;
            }

            data.forEach(food => {
                const card = document.createElement("div");
                card.className = "food-card";
                card.style.backgroundColor = categoryColors[food.category] || "#ffffff";

                card.innerHTML = `
                    <h3>${food.name}</h3>
                    <p><b>Category:</b> ${food.category}</p>
                    <p>🔥 Calories: ${food.calories}</p>
                    <p>💪 Protein: ${food.protein} g</p>
                    <p>🧈 Fat: ${food.fat} g</p>
                    <p>🍞 Carbs: ${food.carbs} g</p>
                `;
                resultsDiv.appendChild(card);
            });
        });
}
