// The frontend is served by FastAPI, so use the same origin.
const API_URL = window.location.origin;
const $ = id => document.getElementById(id);
let lastTranslation = null;

async function checkHealth() {
  try {
    const response = await fetch(`${API_URL}/api/health`);
    const data = await response.json();
    if (!response.ok) throw new Error(data.detail || `HTTP ${response.status}`);
    $("serverStatus").textContent = `Backend connected · Adapters: ${(data.available_adapters || []).join(", ") || "none loaded"}`;
    if (!data.available_adapters || data.available_adapters.length === 0) {
      $("serverStatus").textContent += " · Check adapter paths";
    }
  } catch (error) {
    $("serverStatus").textContent = `Backend unavailable: ${error.message}`;
    $("serverStatus").classList.add("error");
  }
}

$("translateBtn").addEventListener("click", async () => {
  const source_text = $("sourceText").value.trim();
  const dialect = $("dialect").value;
  if (!source_text) {
    $("status").textContent = "Please enter an English sentence first.";
    $("status").classList.add("error");
    return;
  }
  const button = $("translateBtn");
  button.disabled = true;
  button.textContent = "Translating...";
  $("status").classList.remove("error");
  $("status").textContent = "Sending text to the translation model...";
  $("translatedText").value = "";
  try {
    const response = await fetch(`${API_URL}/api/v1/translate`, {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({
        source_text,
        source_lang: "eng_Latn",
        target_lang: "bcl_North",
        dialect
      })
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.detail || `HTTP ${response.status}`);
    if (data.status !== "success" || !data.translated_text) {
      throw new Error("The API did not return a translation.");
    }
    $("translatedText").value = data.translated_text;
    $("confidence").textContent = data.confidence_score == null
      ? "Not available (not calibrated)" : `${(data.confidence_score * 100).toFixed(1)}%`;
    $("latency").textContent = `${data.inference_latency_ms ?? "—"} ms`;
    lastTranslation = {source_text, translated_text: data.translated_text, dialect};
    $("status").textContent = `Translation complete · ${data.dialect || dialect}`;
  } catch (error) {
    $("status").textContent = `Translation failed: ${error.message}`;
    $("status").classList.add("error");
  } finally {
    button.disabled = false;
    button.textContent = "Translate";
  }
});

$("copyBtn").addEventListener("click", async () => {
  const value = $("translatedText").value;
  if (!value) { $("status").textContent = "Nothing to copy yet."; return; }
  try {
    await navigator.clipboard.writeText(value);
    $("status").textContent = "Translation copied.";
  } catch {
    $("translatedText").select();
    document.execCommand("copy");
    $("status").textContent = "Translation copied.";
  }
});

$("feedbackBtn").addEventListener("click", async () => {
  if (!lastTranslation) {
    $("status").textContent = "Translate a sentence before submitting feedback.";
    return;
  }
  try {
    const response = await fetch(`${API_URL}/api/v1/feedback`, {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({
        ...lastTranslation,
        corrected_translation: $("correction").value.trim(),
        source_lang: "eng_Latn",
        target_lang: "bcl_North",
        feedback_type: "inaccurate"
      })
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.detail || `HTTP ${response.status}`);
    $("status").textContent = data.message || "Feedback saved.";
    $("correction").value = "";
  } catch (error) {
    $("status").textContent = `Feedback failed: ${error.message}`;
    $("status").classList.add("error");
  }
});

$("sourceText").addEventListener("keydown", event => {
  if (event.ctrlKey && event.key === "Enter") $("translateBtn").click();
});
checkHealth();
