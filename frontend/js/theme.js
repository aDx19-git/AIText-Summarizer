/**
 * Theme Manager (Dark / Light mode with localStorage persistence)
 */

const THEME_STORAGE_KEY = "ai_summarizer_theme";
const THEME_DARK = "dark";
const THEME_LIGHT = "light";

export function initTheme() {
  const savedTheme = localStorage.getItem(THEME_STORAGE_KEY) || THEME_DARK;
  applyTheme(savedTheme);

  const toggleBtn = document.getElementById("themeToggleBtn");
  if (toggleBtn) {
    toggleBtn.addEventListener("click", () => {
      const currentTheme = document.documentElement.getAttribute("data-theme") || THEME_DARK;
      const nextTheme = currentTheme === THEME_DARK ? THEME_LIGHT : THEME_DARK;
      applyTheme(nextTheme);
    });
  }
}

export function applyTheme(theme) {
  document.documentElement.setAttribute("data-theme", theme);
  localStorage.setItem(THEME_STORAGE_KEY, theme);

  const toggleBtn = document.getElementById("themeToggleBtn");
  if (toggleBtn) {
    toggleBtn.setAttribute("aria-label", `Switch to ${theme === THEME_DARK ? "light" : "dark"} mode`);
    toggleBtn.setAttribute("title", `Switch to ${theme === THEME_DARK ? "light" : "dark"} mode`);
  }
}
