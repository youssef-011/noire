const checkout = document.querySelector("[data-checkout]");
if (checkout) {
  const button = checkout.querySelector("button");
  const status = checkout.querySelector("[data-status]");
  checkout.addEventListener("submit", () => {
    button.disabled = true;
    status.textContent = "Submitting your demo order…";
  });
  window.addEventListener("pageshow", event => {
    if (event.persisted && status.textContent) {
      button.disabled = false;
      status.textContent = "";
    }
  });
}
