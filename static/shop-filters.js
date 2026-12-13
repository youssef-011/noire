const panel = document.querySelector(".filter-panel");
const mobile = window.matchMedia("(max-width: 600px)");

if (panel) {
  const adapt = () => {
    panel.open = !mobile.matches;
  };
  adapt();
  mobile.addEventListener("change", adapt);
}
