function login() {
    const user = document.getElementById("username").value;
    const pass = document.getElementById("password").value;

    if (!user || !pass) {
        document.getElementById("error").innerText = "All fields required";
        return;
    }

    window.location.href = "app.html";
}

function logout() {
    window.location.href = "login.html";
}

function getRecommendations() {
    const mood = document.getElementById("mood").value;
    const results = document.getElementById("results");

    results.innerHTML = "";

    if (!mood) {
        alert("Please select a mood");
        return;
    }

    fetch(`http://127.0.0.1:5000/recommend?mood=${encodeURIComponent(mood)}`)

        .then(res => res.json())
        .then(places => {
            places.forEach(place => {
                const card = document.createElement("div");
                card.className = "card";

                card.innerHTML = `
                    <div class="place-name">${place.name}</div>
                    <div class="category">${place.category}</div>
                    <div class="rating">⭐ ${place.rating}</div>
                    <div class="address">${place.address}</div>
                    <a 
                        class="map-link"
                        href="https://www.google.com/maps?q=${place.latitude},${place.longitude}"
                        target="_blank">
                        View on Map
                    </a>
                `;

                results.appendChild(card);
            });
        })
        .catch(() => {
            alert("Error fetching recommendations");
        });
}
