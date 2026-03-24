const IMAGE_MODELS = {
    flux:         "FLUX — best quality",
    sdxl:         "SDXL — stable diffusion",
    gemini_image: "Gemini 2.5 Flash — text in images"
};

const VIDEO_MODELS = {
    wan21: "Wan 2.2 — free video"
};

function updateModelDropdown() {
    const outputType  = document.querySelector('input[name="output_type"]:checked').value;
    const mode        = document.querySelector('input[name="mode"]:checked').value;
    const dropdown    = document.getElementById("model-dropdown");
    const modelSelect = document.getElementById("model-select");

    if (mode === "manual") {
        dropdown.style.display = "block";
        modelSelect.innerHTML  = "";
        const models = outputType === "image" ? IMAGE_MODELS : VIDEO_MODELS;
        Object.entries(models).forEach(([key, label]) => {
            const opt   = document.createElement("option");
            opt.value   = key;
            opt.textContent = label;
            modelSelect.appendChild(opt);
        });
    } else {
        dropdown.style.display = "none";
    }
}

document.addEventListener("DOMContentLoaded", () => {
    document.querySelectorAll('input[name="output_type"], input[name="mode"]')
        .forEach(el => el.addEventListener("change", updateModelDropdown));
    updateModelDropdown();
});