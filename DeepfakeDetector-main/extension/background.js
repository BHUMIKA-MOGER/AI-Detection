chrome.runtime.onMessage.addListener((msg, sender) => {

  if (msg.type === "capture") {

    chrome.tabs.captureVisibleTab(null, { format: "png" }, async (imageDataUrl) => {

      try {
        console.log("Screenshot captured");

        // 🔹 Convert base64 → blob
        const response = await fetch(imageDataUrl);
        const blob = await response.blob();

        // 🔥 CREATE IMAGE FROM BLOB
        const imageBitmap = await createImageBitmap(blob);

        const rect = msg.rect;

        console.log("Selected Area:", rect);

        // 🔥 CREATE CANVAS FOR CROPPING
        const canvas = new OffscreenCanvas(rect.width, rect.height);
        const ctx = canvas.getContext("2d");

        // 🔥 CROP THE SELECTED AREA
        ctx.drawImage(
          imageBitmap,
          rect.x, rect.y, rect.width, rect.height, // source (crop)
          0, 0, rect.width, rect.height           // destination
        );

        // 🔹 Convert cropped image to blob
        const croppedBlob = await canvas.convertToBlob({ type: "image/png" });

        // 🔹 Send to backend
        let formData = new FormData();
        formData.append("file", croppedBlob, "crop.png");

        let res = await fetch("http://127.0.0.1:5000/predict", {
          method: "POST",
          body: formData
        });

        let data = await res.json();

        console.log("DATA RECEIVED:", data);

        if (data.error) {
          alert("Error: " + data.error);
          return;
        }

        let label = data.label || data.prediction;
        let confidence = data.confidence;

        // 🔥 DISPLAY RESULT ON SCREEN
        chrome.scripting.executeScript({
          target: { tabId: sender.tab.id },
          func: (prediction, confidence) => {

            console.log("INJECTED SCRIPT RUNNING");

            let box = document.createElement("div");
            box.innerText = prediction + " (" + confidence + ")";
            box.style.position = "fixed";
            box.style.top = "20px";
            box.style.right = "20px";
            box.style.background = "#000";
            box.style.color = "white";
            box.style.padding = "18px 30px";
            box.style.borderRadius = "12px";
            box.style.zIndex = 99999;
            box.style.fontSize = "18px";
            box.style.boxShadow = "0 0 10px rgba(0,0,0,0.5)";

            document.body.appendChild(box);

            setTimeout(() => box.remove(), 4000);
          },
          args: [label, confidence]
        });

      } catch (err) {
        console.log("ERROR:", err);
      }

    });

  }
});