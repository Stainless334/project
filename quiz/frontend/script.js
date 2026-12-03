const API_URL = "https://stainless-quiz-api.onrender.com";

document.addEventListener("DOMContentLoaded", function () {

    const quizForm = document.getElementById("quiz-form");
    const loadingScreen = document.getElementById("loading-screen");
    const errorMessage = document.getElementById("error-message");
    const startButton = document.getElementById("start-button");

    const durationRadios = document.querySelectorAll(
        'input[name="duration"]'
    );

    const customDuration = document.getElementById("custom-duration");


    // CUSTOM DURATION HANDLING

    if (customDuration) {

        customDuration.addEventListener("input", function () {

            if (this.value !== "") {
                durationRadios.forEach(function (radio) {
                    radio.checked = false;
                });
            } else {
                document.querySelector(
                    'input[name="duration"][value="5"]'
                ).checked = true;
            }

        });

        durationRadios.forEach(function (radio) {

            radio.addEventListener("change", function () {
                customDuration.value = "";
            });

        });
    }


    // QUIZ FORM SUBMISSION

    quizForm.addEventListener("submit", async function (event) {

        event.preventDefault();

        errorMessage.hidden = true;

        const topic = document.getElementById("topic").value.trim();
        const level = document.getElementById("level").value;
        const number = Number(document.getElementById("number").value);

        const selectedDuration = document.querySelector(
            'input[name="duration"]:checked'
        );

        const duration = customDuration.value !== ""
            ? Number(customDuration.value)
            : Number(selectedDuration?.value);


        // BASIC VALIDATION

        if (!topic) {
            showError("Please enter a quiz topic.");
            return;
        }

        if (!Number.isInteger(number) || number < 5 || number > 30) {
            showError("Question count must be between 5 and 30.");
            return;
        }

        if (!Number.isInteger(duration) || duration < 1 || duration > 180) {
            showError("Duration must be between 1 and 180 minutes.");
            return;
        }


        // SHOW LOADING SCREEN
        loadingScreen.hidden = false;
        loadingScreen.classList.add("active");
        startButton.disabled = true;


        try {

            const response = await fetch(`${API_URL}/api/quiz/start`, {

                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    topic: topic,
                    level: level,
                    number: number,
                    duration_minutes: duration
                })

            });


            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.error || "Unable to start quiz.");
            }


            // SAVE QUIZ INFORMATION

            sessionStorage.setItem("quiz_id", data.quiz_id);
            sessionStorage.setItem("quiz_questions", JSON.stringify(data.questions));
            sessionStorage.setItem("quiz_topic", data.topic);
            sessionStorage.setItem("quiz_level", data.level);
            sessionStorage.setItem("quiz_duration", data.duration_seconds);
            sessionStorage.setItem("quiz_answers", JSON.stringify({}));

            sessionStorage.setItem(
                "deadline",
                Date.now() + data.duration_seconds * 1000
            );


            // OPEN QUIZ PAGE

            window.location.href = "quiz.html";


        } catch (error) {

            console.error("Quiz error:", error);

            loadingScreen.classList.remove("active");
            loadingScreen.hidden = true;
            startButton.disabled = false;

            showError(error.message || "Something went wrong. Please try again.");

        }

    });


    // ERROR MESSAGE FUNCTION

    function showError(message) {
        errorMessage.textContent = message;
        errorMessage.hidden = false;
    }

});
