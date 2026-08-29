/**
 * Backend API Client for AI Text Summarizer with multilingual payload support
 */

import { t } from "./i18n.js";

const API_BASE_URL = window.location.origin.includes(":8000") || window.location.origin.includes(":3000")
  ? "" 
  : "http://localhost:8000";

const DEFAULT_TIMEOUT_MS = 45000;

/**
 * Sends text to the backend summarizer endpoint.
 * @param {string} text - Raw input text
 * @param {string} length - SummaryLength enum ('short', 'medium', 'detailed')
 * @param {string} language - Target language code ('auto', 'en', 'uz', 'ru')
 * @returns {Promise<Object>} API Response JSON
 */
export async function summarizeText(text, length = "medium", language = "auto") {
  const controller = new AbortController();
  const timeoutId = setTimeout(() => controller.abort(), DEFAULT_TIMEOUT_MS);

  try {
    const response = await fetch(`${API_BASE_URL}/api/v1/summarize`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "Accept": "application/json",
      },
      body: JSON.stringify({ text, length, language }),
      signal: controller.signal,
    });

    clearTimeout(timeoutId);

    const data = await response.json().catch(() => null);

    if (!response.ok) {
      if (response.status === 422) {
        const errorDetail = data?.detail || t("errMinChars");
        throw new Error(errorDetail);
      }
      const message = data?.detail || t("errGeneric");
      throw new Error(message);
    }

    if (!data) {
      throw new Error(t("errGeneric"));
    }

    return data;

  } catch (error) {
    clearTimeout(timeoutId);

    if (error.name === "AbortError") {
      throw new Error("Request timed out. Please try again.");
    }

    if (error instanceof TypeError && error.message.includes("Failed to fetch")) {
      throw new Error(t("errNetwork"));
    }

    throw error;
  }
}
