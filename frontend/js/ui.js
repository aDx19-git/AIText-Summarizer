/**
 * UI Controller for DOM Manipulation and State Rendering
 */

import { countWords, formatReadingTime, MIN_TEXT_LENGTH } from "./utils.js";
import { t } from "./i18n.js";

// DOM Element Cache
const elements = {
  inputText: document.getElementById("inputText"),
  charCount: document.getElementById("charCount"),
  wordCount: document.getElementById("wordCount"),
  minThreshold: document.getElementById("minThreshold"),
  summarizeBtn: document.getElementById("summarizeBtn"),
  summarizeBtnText: document.getElementById("summarizeBtnText"),
  summarizeBtnSpinner: document.getElementById("summarizeBtnSpinner"),
  clearBtn: document.getElementById("clearBtn"),
  alertBanner: document.getElementById("alertBanner"),
  alertMessage: document.getElementById("alertMessage"),
  resultsSection: document.getElementById("resultsSection"),
  summaryText: document.getElementById("summaryText"),
  keyPointsList: document.getElementById("keyPointsList"),
  keywordsContainer: document.getElementById("keywordsContainer"),
  copyBtn: document.getElementById("copyBtn"),
  copyBtnText: document.getElementById("copyBtnText"),
  
  // Stats elements
  origChars: document.getElementById("origChars"),
  origWords: document.getElementById("origWords"),
  origReadingTime: document.getElementById("origReadingTime"),
  summChars: document.getElementById("summChars"),
  summWords: document.getElementById("summWords"),
  summReadingTime: document.getElementById("summReadingTime"),
  reductionBadge: document.getElementById("reductionBadge"),
  
  // File Dropzone
  dropzone: document.getElementById("fileDropzone"),
  fileInput: document.getElementById("fileInput"),
};

let copyTimeoutId = null;

/**
 * Updates live character and word counters in the UI.
 * @param {string} text 
 */
export function updateCounters(text) {
  const chars = (text || "").length;
  const words = countWords(text);

  if (elements.charCount) elements.charCount.textContent = chars.toLocaleString();
  if (elements.wordCount) elements.wordCount.textContent = words.toLocaleString();

  if (elements.minThreshold) {
    if (chars >= MIN_TEXT_LENGTH) {
      elements.minThreshold.classList.add("valid");
    } else {
      elements.minThreshold.classList.remove("valid");
    }
  }
}

/**
 * Sets button loading state and prevents double submits.
 * @param {boolean} isLoading 
 */
export function setLoadingState(isLoading) {
  if (!elements.summarizeBtn) return;

  elements.summarizeBtn.disabled = isLoading;
  if (elements.clearBtn) elements.clearBtn.disabled = isLoading;
  if (elements.inputText) elements.inputText.disabled = isLoading;

  if (isLoading) {
    elements.summarizeBtnSpinner?.classList.remove("hidden");
    if (elements.summarizeBtnText) elements.summarizeBtnText.textContent = t("analyzingBtn");
  } else {
    elements.summarizeBtnSpinner?.classList.add("hidden");
    if (elements.summarizeBtnText) elements.summarizeBtnText.textContent = t("summarizeBtn");
  }
}

/**
 * Displays error or alert banner.
 * @param {string} message 
 */
export function showAlert(message) {
  if (!elements.alertBanner || !elements.alertMessage) return;
  elements.alertMessage.textContent = message;
  elements.alertBanner.classList.remove("hidden");
  elements.alertBanner.scrollIntoView({ behavior: "smooth", block: "nearest" });
}

/**
 * Hides alert banner.
 */
export function hideAlert() {
  if (elements.alertBanner) {
    elements.alertBanner.classList.add("hidden");
  }
}

/**
 * Renders the full summarization results and statistics into the DOM.
 * @param {Object} data - SummarizeResponse from backend
 */
export function renderResults(data) {
  hideAlert();

  // Summary Text
  if (elements.summaryText) {
    elements.summaryText.textContent = data.summary;
  }

  // Key Points List
  if (elements.keyPointsList) {
    elements.keyPointsList.innerHTML = "";
    if (Array.isArray(data.key_points) && data.key_points.length > 0) {
      data.key_points.forEach((point) => {
        const li = document.createElement("li");
        li.className = "key-point-item";
        li.innerHTML = `
          <span class="key-point-bullet"></span>
          <span>${escapeHtml(point)}</span>
        `;
        elements.keyPointsList.appendChild(li);
      });
      elements.keyPointsList.parentElement?.classList.remove("hidden");
    } else {
      elements.keyPointsList.parentElement?.classList.add("hidden");
    }
  }

  // Keywords Chips
  if (elements.keywordsContainer) {
    elements.keywordsContainer.innerHTML = "";
    if (Array.isArray(data.keywords) && data.keywords.length > 0) {
      data.keywords.forEach((keyword) => {
        const span = document.createElement("span");
        span.className = "keyword-chip";
        span.textContent = keyword;
        elements.keywordsContainer.appendChild(span);
      });
      elements.keywordsContainer.parentElement?.classList.remove("hidden");
    } else {
      elements.keywordsContainer.parentElement?.classList.add("hidden");
    }
  }

  // Original Stats
  if (elements.origChars) elements.origChars.textContent = data.original_stats.char_count.toLocaleString();
  if (elements.origWords) elements.origWords.textContent = data.original_stats.word_count.toLocaleString();
  if (elements.origReadingTime) {
    elements.origReadingTime.textContent = formatReadingTime(data.original_stats.estimated_reading_time_sec);
  }

  // Summary Stats
  if (elements.summChars) elements.summChars.textContent = data.summary_stats.char_count.toLocaleString();
  if (elements.summWords) elements.summWords.textContent = data.summary_stats.word_count.toLocaleString();
  if (elements.summReadingTime) {
    elements.summReadingTime.textContent = formatReadingTime(data.summary_stats.estimated_reading_time_sec);
  }
  if (elements.reductionBadge) {
    const red = data.summary_stats.reduction_percentage;
    elements.reductionBadge.textContent = red > 0 ? `-${red}% ${t("reductionSuffix")}` : t("noReduction");
  }

  // Show results section
  if (elements.resultsSection) {
    elements.resultsSection.classList.remove("hidden");
    elements.resultsSection.scrollIntoView({ behavior: "smooth", block: "start" });
  }
}

/**
 * Clears and resets all inputs, results, and counters.
 */
export function resetApp() {
  if (elements.inputText) {
    elements.inputText.value = "";
    elements.inputText.disabled = false;
  }
  if (elements.fileInput) elements.fileInput.value = "";
  
  updateCounters("");
  hideAlert();
  
  if (elements.resultsSection) {
    elements.resultsSection.classList.add("hidden");
  }
  if (elements.summaryText) elements.summaryText.textContent = "";
  if (elements.keyPointsList) elements.keyPointsList.innerHTML = "";
  if (elements.keywordsContainer) elements.keywordsContainer.innerHTML = "";

  setLoadingState(false);
  if (elements.inputText) elements.inputText.focus();
}

/**
 * Sets visual feedback on the copy button when clicked.
 */
export function triggerCopyFeedback() {
  if (!elements.copyBtn || !elements.copyBtnText) return;

  if (copyTimeoutId) clearTimeout(copyTimeoutId);

  elements.copyBtn.classList.add("copied");
  elements.copyBtnText.textContent = t("copied");

  copyTimeoutId = setTimeout(() => {
    elements.copyBtn.classList.remove("copied");
    elements.copyBtnText.textContent = t("copySummary");
  }, 2200);
}

/**
 * Escapes HTML characters for safe rendering.
 * @param {string} str 
 * @returns {string}
 */
function escapeHtml(str) {
  return String(str)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#039;");
}
