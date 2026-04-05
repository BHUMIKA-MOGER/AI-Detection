// =========================
// 🔹 CREATE FLOATING BOX (SAFE)
// =========================
var box = document.getElementById("sentiment-box");
var hideTimer = null;
if (!box) {
    box = document.createElement("div");
    box.id = "sentiment-box";

    box.style.position = "fixed";
    box.style.top = "20px";
    box.style.right = "20px";
    box.style.background = "black";
    box.style.color = "white";
    box.style.padding = "12px";
    box.style.zIndex = "9999";
    box.style.borderRadius = "10px";
    box.style.display = "block";

// Clear previous timer
    clearTimeout(hideTimer);

// Hide after 7 seconds
    hideTimer = setTimeout(() => {
    box.style.display = "none";
    }, 7000);
    box.style.fontSize = "14px";
    box.style.fontFamily = "Arial, sans-serif";
    box.style.boxShadow = "0px 0px 10px rgba(0,0,0,0.3)";

    document.body.appendChild(box);
}


// =========================
// 🔹 HIGHLIGHT FUNCTION
// =========================
function highlightText(color) {
    let selection = window.getSelection();

    if (!selection.rangeCount) return;

    let range = selection.getRangeAt(0);

    let span = document.createElement("span");
    span.style.backgroundColor = color;
    span.style.padding = "2px";

    try {
        range.surroundContents(span);
        selection.removeAllRanges(); // optional: clear selection
    } catch (e) {
        console.log("Highlight failed:", e);
    }
}


// =========================
// 🔹 LIVE TEXT DETECTION
// =========================
var timeout = null;

document.addEventListener("selectionchange", () => {

    clearTimeout(timeout);

    timeout = setTimeout(async () => {

        let selectedText = window.getSelection().toString().trim();

        if (selectedText.length < 3) {
           return;
        }

        try {
            let response = await fetch("http://127.0.0.1:5001/predict", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({ text: selectedText })
            });

            let data = await response.json();

            let sentiment = data.sentiment || "N/A";
            let sentScore = data.sent_score ? data.sent_score.toFixed(2) : "0.00";

            let aiLabel = data.ai_label || "N/A";
            let aiScore = data.ai_score ? data.ai_score.toFixed(2) : "0.00";

            // =========================
            // 🔹 UPDATE UI
            // =========================
            box.innerText =
`Sentiment: ${sentiment} (${sentScore})
Generated: ${aiLabel} (${aiScore})`;


            // =========================
            // 🔹 COLOR + HIGHLIGHT
            // =========================
            if (sentiment === "POSITIVE") {
                box.style.background = "#28a745";
                highlightText("lightgreen");
            } 
            else if (sentiment === "NEGATIVE") {
                box.style.background = "#dc3545";
                highlightText("#ffcccc");
            } 
            else {
                box.style.background = "#6c757d";
            }

            box.style.display = "block";

        } catch (error) {
            console.error("Fetch error:", error);
        }

    }, 400);
});