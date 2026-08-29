/**
 * Utility functions for client-side text processing, validation, and formatting.
 */

import { t } from "./i18n.js";

export const MIN_TEXT_LENGTH = 50;
export const MAX_TEXT_LENGTH = 50000;

/**
 * Counts words accurately matching word boundaries across Latin, Cyrillic, and Uzbek apostrophes.
 * @param {string} text 
 * @returns {number}
 */
export function countWords(text) {
  if (!text || !text.trim()) return 0;
  const matches = text.trim().match(/\b[\w\p{L}'`ʻ‘’-]+\b/gu);
  return matches ? matches.length : 0;
}

/**
 * Formats seconds into a human-readable duration (e.g., "15s", "1m 30s").
 * @param {number} totalSeconds 
 * @returns {string}
 */
export function formatReadingTime(totalSeconds) {
  if (!totalSeconds || totalSeconds <= 0) return "0s";
  if (totalSeconds < 60) return `${totalSeconds}s`;
  
  const minutes = Math.floor(totalSeconds / 60);
  const remainingSeconds = totalSeconds % 60;
  return remainingSeconds > 0 ? `${minutes}m ${remainingSeconds}s` : `${minutes}m`;
}

/**
 * Validates text input before sending to backend with localized messages.
 * @param {string} text 
 * @returns {{ valid: boolean, message?: string }}
 */
export function validateInputText(text) {
  const trimmed = (text || "").trim();
  if (!trimmed) {
    return { valid: false, message: t("errEmpty") };
  }
  if (trimmed.length < MIN_TEXT_LENGTH) {
    return {
      valid: false,
      message: `${t("errMinChars")} (${trimmed.length}/${MIN_TEXT_LENGTH})`
    };
  }
  if (trimmed.length > MAX_TEXT_LENGTH) {
    return {
      valid: false,
      message: t("errMaxChars")
    };
  }
  return { valid: true };
}
