async function uploadResume() {

    const fileInput =
        document.getElementById("resumeFile");

    const file = fileInput.files[0];

    if (!file) {

        alert("Please upload a resume");

        return;
    }

    const formData = new FormData();

    formData.append("resume", file);

    document.getElementById("loading").innerText =
        "Analyzing...";

    try {

        const response = await fetch(
            "http://127.0.0.1:5000/analyze-resume",
            {
                method: "POST",
                body: formData
            }
        );

        const data = await response.json();

        document.getElementById("loading").innerText = "";

        document.getElementById("results").innerHTML = `
            <h2>Resume Score: ${data.score}</h2>
        `;

    } catch (error) {

        document.getElementById("loading").innerText =
            "Error analyzing resume";
    }
}