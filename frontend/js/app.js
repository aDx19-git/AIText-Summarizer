/**
 * Main Application Orchestrator with Multilingual & Theme Support
 */

import { initTheme } from "./theme.js";
import { summarizeText } from "./api.js";
import { validateInputText } from "./utils.js";
import {
  getSavedLanguage,
  getCurrentLanguage,
  setLanguage,
  t,
} from "./i18n.js";
import {
  updateCounters,
  setLoadingState,
  showAlert,
  hideAlert,
  renderResults,
  resetApp,
  triggerCopyFeedback,
} from "./ui.js";

// Application State
let currentLength = "medium";

document.addEventListener("DOMContentLoaded", () => {
  // 1. Initialize Theme & Language
  initTheme();
  const initialLang = getSavedLanguage();
  setLanguage(initialLang);

  // 2. DOM Elements
  const inputText = document.getElementById("inputText");
  const summarizeBtn = document.getElementById("summarizeBtn");
  const clearBtn = document.getElementById("clearBtn");
  const copyBtn = document.getElementById("copyBtn");
  const lengthBtns = document.querySelectorAll(".length-btn");
  const langBtns = document.querySelectorAll(".lang-btn");
  const fileDropzone = document.getElementById("fileDropzone");
  const fileInput = document.getElementById("fileInput");
  const summaryText = document.getElementById("summaryText");

  // 3. Language Selector Event
  langBtns.forEach((btn) => {
    btn.addEventListener("click", () => {
      const selectedLang = btn.getAttribute("data-lang");
      if (selectedLang) {
        setLanguage(selectedLang);
      }
    });
  });

  // 4. Textarea Input Event (Live Counters)
  if (inputText) {
    inputText.addEventListener("input", () => {
      updateCounters(inputText.value);
      if (inputText.value.trim().length >= 50) {
        hideAlert();
      }
    });

    // Keyboard shortcut: Ctrl+Enter or Cmd+Enter to summarize
    inputText.addEventListener("keydown", (e) => {
      if ((e.ctrlKey || e.metaKey) && e.key === "Enter") {
        e.preventDefault();
        handleSummarize();
      }
    });
  }

  // 5. Summary Length Selection
  lengthBtns.forEach((btn) => {
    btn.addEventListener("click", () => {
      lengthBtns.forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      currentLength = btn.getAttribute("data-length") || "medium";
    });
  });

  // 6. File Drag & Drop + File Selector
  if (fileDropzone && fileInput) {
    fileDropzone.addEventListener("click", () => fileInput.click());

    fileInput.addEventListener("change", (e) => {
      const file = e.target.files?.[0];
      if (file) handleFileRead(file);
    });

    // Drag and Drop Events
    ["dragenter", "dragover"].forEach((eventName) => {
      fileDropzone.addEventListener(eventName, (e) => {
        e.preventDefault();
        e.stopPropagation();
        fileDropzone.classList.add("dragover");
      });
    });

    ["dragleave", "drop"].forEach((eventName) => {
      fileDropzone.addEventListener(eventName, (e) => {
        e.preventDefault();
        e.stopPropagation();
        fileDropzone.classList.remove("dragover");
      });
    });

    fileDropzone.addEventListener("drop", (e) => {
      const file = e.dataTransfer?.files?.[0];
      if (file) handleFileRead(file);
    });
  }

  // 7. Summarize Action
  async function handleSummarize() {
    const text = inputText?.value || "";
    const validation = validateInputText(text);

    if (!validation.valid) {
      showAlert(validation.message || t("errEmpty"));
      return;
    }

    try {
      hideAlert();
      setLoadingState(true);

      const targetLang = getCurrentLanguage();
      const result = await summarizeText(text.trim(), currentLength, targetLang);
      renderResults(result);

    } catch (error) {
      showAlert(error.message || t("errGeneric"));
    } finally {
      setLoadingState(false);
    }
  }

  if (summarizeBtn) {
    summarizeBtn.addEventListener("click", handleSummarize);
  }

  // 8. Clear / Reset Action
  if (clearBtn) {
    clearBtn.addEventListener("click", () => {
      resetApp();
    });
  }

  // 9. Copy to Clipboard Action
  if (copyBtn) {
    copyBtn.addEventListener("click", async () => {
      const textToCopy = summaryText?.textContent || "";
      if (!textToCopy.trim()) return;

      try {
        await navigator.clipboard.writeText(textToCopy);
        triggerCopyFeedback();
      } catch (err) {
        showAlert(t("copyFailed"));
      }
    });
  }

  // Initial Counter Update
  if (inputText) {
    updateCounters(inputText.value);
  }
});

/**
 * Reads text from an uploaded or dropped .txt file
 * @param {File} file 
 */
function handleFileRead(file) {
  if (!file.name.toLowerCase().endsWith(".txt") && file.type !== "text/plain") {
    showAlert(t("errInvalidFile"));
    return;
  }

  if (file.size > 2 * 1024 * 1024) {
    showAlert(t("errFileTooLarge"));
    return;
  }

  const reader = new FileReader();
  reader.onload = (event) => {
    const content = event.target?.result;
    const inputText = document.getElementById("inputText");
    if (inputText && typeof content === "string") {
      inputText.value = content;
      updateCounters(content);
      hideAlert();
      inputText.focus();
    }
  };

  reader.onerror = () => {
    showAlert(t("errGeneric"));
  };

  reader.readAsText(file, "UTF-8");
}
