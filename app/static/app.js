const copyButton = document.querySelector("#copy-draft");

if (copyButton) {
  copyButton.addEventListener("click", async () => {
    const target = document.querySelector(`#${copyButton.dataset.copyTarget}`);
    if (!target) return;

    try {
      await navigator.clipboard.writeText(target.value);
      copyButton.textContent = "Copied";
      window.setTimeout(() => {
        copyButton.textContent = "Copy draft";
      }, 1800);
    } catch {
      target.select();
      copyButton.textContent = "Selected";
      window.setTimeout(() => {
        copyButton.textContent = "Copy draft";
      }, 1800);
    }
  });
}
