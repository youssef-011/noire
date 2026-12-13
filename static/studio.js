const editor = document.querySelector("[data-track-edits]");
if (editor) {
  const warn = event => {
    event.preventDefault();
    event.returnValue = true;
  };
  editor.addEventListener("input", () => window.addEventListener("beforeunload", warn));
  editor.addEventListener("submit", () => window.removeEventListener("beforeunload", warn));
}
