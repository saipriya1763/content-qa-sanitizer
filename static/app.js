document.addEventListener("DOMContentLoaded", () => {
  const q = document.getElementById("trailerSearch");
  if (q) {
    q.addEventListener("input", () => {
      const v = q.value.toLowerCase().trim();
      document.querySelectorAll("[data-trailer-item]").forEach((el) => {
        el.style.display = el.dataset.search.includes(v) ? "" : "none";
      });
    });
  }
  const copyBtn = document.getElementById("copySanitized");
  const box = document.getElementById("approvedText");
  if (copyBtn && box) {
    copyBtn.addEventListener("click", async () => {
      try {
        await navigator.clipboard.writeText(box.value);
        copyBtn.textContent = "Copied";
        setTimeout(() => { copyBtn.textContent = "Copy Output"; }, 1400);
      } catch {}
    });
  }
  const form = document.getElementById("reviewForm");
  let dirty = false;
  if (box && form) {
    box.addEventListener("input", () => { dirty = true; });
    form.addEventListener("submit", () => { dirty = false; });
    window.addEventListener("beforeunload", (e) => {
      if (dirty) { e.preventDefault(); e.returnValue = ""; }
    });
  }
});
