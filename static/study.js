// ================================
// Get HTML Elements
// ================================

const questionBox = document.getElementById("question");
const length = document.querySelector('input[name="length"]:checked').value;
const sendButton = document.getElementById("send-btn");
const answerDiv = document.getElementById("chat-container");


// ================================
// Send Button Click Event
// ================================

sendButton.addEventListener("click", sendQuestion);


// ================================
// Function
// ================================

async function sendQuestion() {

    // Read Question
    const question = questionBox.value.trim();

    // Read Answer Length
    const length = answerType.value;


    // -----------------------------
    // Validation
    // -----------------------------

    if (question === "") {
        alert("Please enter a question.");
        return;
    }


    // -----------------------------
    // Show Loading Message
    // -----------------------------

    answerDiv.innerHTML = "<p>Generating answer...</p>";


    // -----------------------------
    // Data to Send
    // -----------------------------

    const data = {
        question: question,
        length: length
    };
    try {

        // -----------------------------
        // Send Request to Flask
        // -----------------------------

        const response = await fetch("/study", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });


        // -----------------------------
        // Convert JSON Response
        // -----------------------------

        const result = await response.json();


        // -----------------------------
        // Display Answer
        // -----------------------------

        answerDiv.innerHTML = result.answer;


        // -----------------------------
        // Clear Question Box
        // -----------------------------

        questionBox.value = "";
    } catch (error) {
        console.error(error);
        answerDiv.innerHTML =
            "<p>Something went wrong.</p>";
    }
}