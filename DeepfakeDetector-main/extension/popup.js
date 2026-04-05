document.getElementById("capture").addEventListener("click", async () => {

  let [tab] = await chrome.tabs.query({ active: true, currentWindow: true });

  chrome.scripting.executeScript({
    target: { tabId: tab.id },
    func: captureArea
  });

});
function captureArea() {

  let overlay = document.createElement("div");
  overlay.style.position = "fixed";
  overlay.style.top = 0;
  overlay.style.left = 0;
  overlay.style.width = "100%";
  overlay.style.height = "100%";
  overlay.style.background = "rgba(0,0,0,0.2)";
  overlay.style.zIndex = 9999;
  overlay.style.cursor = "crosshair";

  document.body.appendChild(overlay);

  let box = document.createElement("div");
  box.style.position = "fixed";
  box.style.border = "4px dashed red";
  box.style.background = "rgba(255, 0, 0, 0.15)";
  box.style.boxShadow = "0 0 10px red";
  box.style.zIndex = 10000;

  document.body.appendChild(box);

  let startX = 0, startY = 0;

  overlay.onmousedown = (e) => {
    startX = e.clientX;
    startY = e.clientY;

    document.onmousemove = (e2) => {
      let width = e2.clientX - startX;
      let height = e2.clientY - startY;

      box.style.left = (width < 0 ? e2.clientX : startX) + "px";
      box.style.top = (height < 0 ? e2.clientY : startY) + "px";
      box.style.width = Math.abs(width) + "px";
      box.style.height = Math.abs(height) + "px";
    };

    document.onmouseup = (e3) => {

      document.onmousemove = null;
      document.onmouseup = null;

      let rect = {
        x: parseInt(box.style.left),
        y: parseInt(box.style.top),
        width: parseInt(box.style.width),
        height: parseInt(box.style.height)
      };

      document.body.removeChild(overlay);
      document.body.removeChild(box);

      chrome.runtime.sendMessage({
        type: "capture",
        rect: rect
      });
    };
  };
}