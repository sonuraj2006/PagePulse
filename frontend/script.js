async function analyzeWebsite() {

    const url = document.getElementById("urlInput").value;

    const loading = document.getElementById("loading");

    const result = document.getElementById("result");

    const error = document.getElementById("error");

    loading.classList.remove("hidden");

    result.classList.add("hidden");

    error.classList.add("hidden");

    try {

        const response = await fetch(
            "http://127.0.0.1:8000/analyze",
            {
                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    url: url
                })

            }
        );

        const data = await response.json();

        loading.classList.add("hidden");

        if (!response.ok) {

            error.innerHTML = data.detail;

            error.classList.remove("hidden");

            return;

        }

        const statusElement = document.getElementById("status");

if (data.http_status === 200) {
    statusElement.innerHTML = "🟢 " + data.http_status + " OK";
}
else {
    statusElement.innerHTML = "🔴 " + data.http_status;
}
        document.getElementById("time").innerHTML =
            data.response_time_seconds + " seconds";

        document.getElementById("title").innerHTML =
            data.page_title;

        document.getElementById("meta").innerHTML =
            data.meta_description;

        document.getElementById("h1").innerHTML =
            data.h1_count;

        document.getElementById("images").innerHTML =
            data.images_without_alt;

        document.getElementById("words").innerHTML =
            data.approximate_word_count;

        result.classList.remove("hidden");

    } catch (err) {

    loading.classList.add("hidden");

    error.innerHTML =
        "❌ Unable to connect to the backend. Please make sure the FastAPI server is running.";

    error.classList.remove("hidden");
}

}