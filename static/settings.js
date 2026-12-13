const settingsForm = document.querySelector(".settings form");
const proof = document.querySelector(".type-proof");
const fields = settingsForm.elements;
const colors = {midnightNoir:"ink", ivory:"surface", walnut:"accent", antiqueBronze:"rule"};

function updateProof() {
  for (const node of document.querySelectorAll("[data-text]")) {
    const input = fields.namedItem(node.dataset.text);
    if (input) node.textContent = input.value;
  }
  if (!proof) return;
  for (const [key, token] of Object.entries(colors)) {
    const value = fields.namedItem(key).value;
    if (/^#[\da-f]{6}$/i.test(value)) proof.style.setProperty("--" + token, value);
  }
  proof.style.setProperty("--display", '"' + fields.display_font.value + '"');
  proof.style.setProperty("--body", '"' + fields.interface_font.value + '"');
}
settingsForm.addEventListener("input", updateProof);
updateProof();

// Preview only the server-validated bytes. Keep files in the form until the explicit save.
for (const input of settingsForm.querySelectorAll("[data-preview]")) {
  const image = document.querySelector('[data-slot="' + input.name + '"]');
  const remove = fields.namedItem("remove_" + input.name);
  const status = document.querySelector("[data-image-message]");
  const original = image.getAttribute("src");
  let temporary;
  function show() {
    const bundled = image.dataset.original;
    const renamed = fields.brand_name && fields.brand_name.value !== fields.brand_name.defaultValue;
    const source = remove?.checked ? bundled : temporary || original;
    if (source) image.src = source;
    image.hidden = !source || (source === bundled && renamed);
  }
  remove?.addEventListener("change", show);
  fields.brand_name?.addEventListener("input", show);
  input.addEventListener("change", async () => {
    const file = input.files[0];
    if (temporary) URL.revokeObjectURL(temporary);
    temporary = null;
    show();
    if (!file) return;
    const data = new FormData();
    data.append(input.name, file);
    data.append("csrfmiddlewaretoken", fields.csrfmiddlewaretoken.value);
    status.textContent = "Checking " + input.name + "…";
    try {
      const response = await fetch(input.dataset.preview, {method:"POST", body:data, mode:"same-origin"});
      if (input.files[0] !== file) return;
      if (!response.ok || response.headers.get("Content-Type") !== "image/png") {
        status.textContent = response.status === 400 ? await response.text() : "Preview unavailable. Check your session.";
        return;
      }
      const blob = await response.blob();
      if (input.files[0] !== file) return;
      temporary = URL.createObjectURL(blob);
      if (remove) remove.checked = false;
      show();
      status.textContent = "Preview updated. Save to apply the change.";
    } catch {
      status.textContent = "Preview unavailable. Try again.";
    }
  });
}
