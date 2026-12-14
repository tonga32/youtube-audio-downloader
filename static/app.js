const form = document.querySelector("#download-form");
const urlInput = document.querySelector("#url");
const passwordInput = document.querySelector("#password");
const authorized = document.querySelector("#authorized");
const submit = document.querySelector("#submit");
const buttonLabel = document.querySelector("#button-label");
const statusBox = document.querySelector("#status");

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  statusBox.textContent = "";
  statusBox.className = "status";

  if (!authorized.checked) {
    statusBox.textContent = "Confirmá que tenés autorización para descargar este contenido.";
    statusBox.classList.add("error");
    return;
  }

  submit.disabled = true;
  buttonLabel.textContent = "PROCESANDO...";
  statusBox.textContent = "Descargando y convirtiendo el audio. Puede tardar un momento.";

  try {
    const response = await fetch("/api/download", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "X-Access-Password": passwordInput.value
      },
      body: JSON.stringify({ url: urlInput.value.trim(), authorized: authorized.checked })
    });

    const contentType = response.headers.get("content-type") || "";
    if (!response.ok) {
      const result = contentType.includes("application/json")
        ? await response.json()
        : { error: "No se pudo completar la descarga." };
      throw new Error(result.error || "Ocurrió un error.");
    }

    const blob = await response.blob();
    const disposition = response.headers.get("content-disposition") || "";
    const match = disposition.match(/filename\*=UTF-8''([^;]+)|filename="?([^";]+)"?/i);
    const filename = match ? decodeURIComponent(match[1] || match[2]) : "audio.mp3";
    const objectUrl = URL.createObjectURL(blob);
    const link = document.createElement("a");
    link.href = objectUrl;
    link.download = filename;
    document.body.appendChild(link);
    link.click();
    link.remove();
    URL.revokeObjectURL(objectUrl);
    statusBox.textContent = "¡Listo! El MP3 se descargó en tu dispositivo.";
    statusBox.classList.add("success");
  } catch (error) {
    statusBox.textContent = error.message;
    statusBox.classList.add("error");
  } finally {
    submit.disabled = false;
    buttonLabel.textContent = "DESCARGAR MP3";
  }
});
