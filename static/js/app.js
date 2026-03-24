const form        = document.getElementById("generate-form");
const resultBox   = document.getElementById("result-box");
const loader      = document.getElementById("loader");
const loaderText  = document.getElementById("loader-text");
const correctedEl = document.getElementById("corrected-prompt");
const modelUsedEl = document.getElementById("model-used");
const mediaBox    = document.getElementById("media-output");
const downloadBtn = document.getElementById("download-btn");

form.addEventListener("submit", async (e) => {
    e.preventDefault();

    const prompt       = document.getElementById("prompt").value.trim();
    const output_type  = document.querySelector('input[name="output_type"]:checked').value;
    const mode         = document.querySelector('input[name="mode"]:checked').value;
    const manual_model = mode === "manual"
        ? document.getElementById("model-select").value : "";

    if (!prompt) return;

    resultBox.style.display   = "none";
    mediaBox.innerHTML        = "";
    downloadBtn.style.display = "none";
    loader.style.display      = "flex";
    loaderText.textContent    = output_type === "video"
        ? "Generating video — this takes 1 to 3 minutes, please wait..."
        : "Generating image, please wait...";

    try {
        const res = await fetch("/api/generate", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ prompt, output_type, mode, manual_model })
        });

        const data = await res.json();
        loader.style.display = "none";

        if (data.status !== "success") {
            alert("Error: " + data.error);
            return;
        }

        correctedEl.textContent = data.corrected_prompt;
        modelUsedEl.textContent = data.model_used
            + (data.fallback_used ? " (fallback)" : "");

        if (data.output_type === "image") {
            const img = document.createElement("img");
            img.src = data.url;
            img.alt = "Generated image";
            mediaBox.appendChild(img);

            downloadBtn.style.display = "block";
            downloadBtn.onclick = () => {
                const a = document.createElement("a");
                a.href = data.url;
                a.download = "generated.png";
                a.click();
            };

        } else if (data.output_type === "video") {
            const vid = document.createElement("video");
            vid.src      = data.url;
            vid.controls = true;
            vid.autoplay = true;
            vid.style.width         = "100%";
            vid.style.borderRadius  = "14px";
            vid.style.border        = "1px solid #2a2a30";
            vid.style.marginTop     = "0.75rem";
            mediaBox.appendChild(vid);

            downloadBtn.style.display = "block";
            downloadBtn.onclick = () => {
                const a = document.createElement("a");
                a.href     = data.url;
                a.download = "generated.mp4";
                a.click();
            };
        }

        resultBox.style.display = "block";

    } catch (err) {
        loader.style.display = "none";
        alert("Something went wrong: " + err.message);
    }
});