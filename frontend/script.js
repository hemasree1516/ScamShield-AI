async function analyzeMessage() {

    const messageInput = document.getElementById("messageInput");
    const analyzeButton = document.getElementById("analyzeButton");
    const loading = document.getElementById("loading");
    const result = document.getElementById("result");
    const error = document.getElementById("error");

    const message = messageInput.value.trim();


    // Clear previous messages
    error.classList.add("hidden");
    result.classList.add("hidden");


    // Validate input
    if (!message) {

        error.textContent = "Please enter a message to analyze.";
        error.classList.remove("hidden");

        return;
    }


    // Show loading
    loading.classList.remove("hidden");
    analyzeButton.disabled = true;


    try {

        const response = await fetch(
            "http://127.0.0.1:8000/analyze",
            {
                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    message: message
                })
            }
        );


        const data = await response.json();


        if (!response.ok) {

            throw new Error(
                data.detail || "Unable to analyze the message."
            );
        }


        // Display result
        displayResult(data);


    } catch (error) {

        console.error(error);

        document.getElementById("error").textContent =
            "Could not connect to the ScamShield AI server. Make sure FastAPI is running.";

        document.getElementById("error").classList.remove("hidden");

    } finally {

        loading.classList.add("hidden");
        analyzeButton.disabled = false;

    }
}


function displayResult(data) {

    const result = document.getElementById("result");

    const prediction = document.getElementById("prediction");

    const riskScore = document.getElementById("riskScore");

    const category = document.getElementById("category");

    const confidence = document.getElementById("confidence");

    const indicatorList = document.getElementById("indicatorList");


    // Prediction
    prediction.textContent = data.prediction;


    // Risk score
    riskScore.textContent =
        data.risk_score + "%";


    // Category
    category.textContent =
        data.category;


    // Confidence
    confidence.textContent =
        data.confidence + "%";


    // Clear old indicators
    indicatorList.innerHTML = "";


    // Add indicators
    if (data.indicators.length === 0) {

        const item = document.createElement("li");

        item.textContent =
            "No suspicious indicators detected.";

        indicatorList.appendChild(item);

    } else {

        data.indicators.forEach(function(indicator) {

            const item = document.createElement("li");

            item.textContent = indicator;

            indicatorList.appendChild(item);

        });
    }


    // Show result
    result.classList.remove("hidden");
}