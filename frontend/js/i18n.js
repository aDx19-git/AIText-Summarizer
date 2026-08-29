/**
 * Internationalization (i18n) Module
 * Supports English ('en'), Uzbek ('uz'), and Russian ('ru')
 */

export const TRANSLATIONS = {
  en: {
    brandName: "AI Text Summarizer",
    brandBadge: "FastAPI • AI",
    heroTitle: "Turn long text into <span class=\"highlight\">clear insights.</span>",
    heroSubtitle: "Summarize articles, notes, and documents with AI in seconds.",
    sourceText: "Source Text",
    textareaPlaceholder: "Paste your text here in English, Uzbek, or Russian (minimum 50 characters) or upload a .txt file below...",
    charsLabel: "chars",
    wordsLabel: "words",
    minThreshold: "Min. 50 characters",
    dropzoneText: "<strong>Click to upload</strong> or drag and drop a <strong>.txt</strong> file",
    browseFile: "Browse file",
    summaryDepth: "Summary Depth",
    short: "Short",
    shortSub: "~50 words",
    medium: "Medium",
    mediumSub: "~150 words",
    detailed: "Detailed",
    detailedSub: "~300 words",
    summarizeBtn: "Summarize Text",
    analyzingBtn: "Analyzing your text...",
    clearBtn: "Clear",
    aiSummary: "AI Summary",
    copySummary: "Copy Summary",
    copied: "Copied!",
    keyTakeaways: "Key Takeaways",
    extractedKeywords: "Extracted Keywords",
    textAnalytics: "Text Analytics & Reduction",
    originalText: "Original Text",
    summaryCardTitle: "Summary",
    estRead: "Est. Read",
    reductionSuffix: "words",
    noReduction: "0% reduction",
    footerText: "Built with FastAPI • Hugging Face AI • Vanilla JavaScript • Open Source Portfolio",
    errMinChars: "Please enter at least 50 characters.",
    errMaxChars: "Text exceeds maximum allowed length of 50,000 characters.",
    errInvalidFile: "Please select a valid plain text (.txt) file.",
    errFileTooLarge: "Selected file is too large. Please select a file smaller than 2MB.",
    errNetwork: "Unable to connect to the backend server. Please ensure the server is running.",
    errGeneric: "Something went wrong while generating your summary. Please try again.",
    errEmpty: "Please enter or upload text to summarize.",
    copyFailed: "Failed to copy summary to clipboard."
  },
  uz: {
    brandName: "AI Matn Xulosalovchi",
    brandBadge: "FastAPI • AI",
    heroTitle: "Katta matnlarni <span class=\"highlight\">aniq xulosalarga</span> aylantiring.",
    heroSubtitle: "Maqolalar, qaydlar va hujjatlarni sun'iy intellekt bilan soniyalarda jamlang.",
    sourceText: "Manba Matni",
    textareaPlaceholder: "Matnni o'zbek, ingliz yoki rus tilida shu yerga kiriting (kamida 50 ta belgi) yoki quyida .txt fayl yuklang...",
    charsLabel: "belgi",
    wordsLabel: "so'z",
    minThreshold: "Kamida 50 belgi",
    dropzoneText: "<strong>Yuklash uchun bosing</strong> yoki <strong>.txt</strong> faylni bu yerga tashlang",
    browseFile: "Faylni tanlash",
    summaryDepth: "Xulosa Chuqurligi",
    short: "Qisqa",
    shortSub: "~50 so'z",
    medium: "O'rtacha",
    mediumSub: "~150 so'z",
    detailed: "Batafsil",
    detailedSub: "~300 so'z",
    summarizeBtn: "Matnni Xulosalash",
    analyzingBtn: "Matn tahlil qilinmoqda...",
    clearBtn: "Tozalash",
    aiSummary: "AI Xulosasi",
    copySummary: "Nusxa Olish",
    copied: "Nusxalandi!",
    keyTakeaways: "Asosiy Xulosalar",
    extractedKeywords: "Kalit So'zlar",
    textAnalytics: "Matn Tahlili va Qisqarish",
    originalText: "Asl Matn",
    summaryCardTitle: "Xulosa",
    estRead: "O'qish vaqti",
    reductionSuffix: "so'z qisqardi",
    noReduction: "0% qisqarish",
    footerText: "FastAPI • Hugging Face AI • Vanilla JavaScript • Ochiq Kodli Portfolio",
    errMinChars: "Iltimos, kamida 50 ta belgi kiriting.",
    errMaxChars: "Matn maksimal 50 000 belgidan oshmasligi kerak.",
    errInvalidFile: "Iltimos, haqiqiy .txt matnli faylni tanlang.",
    errFileTooLarge: "Tanlangan fayl juda katta. Iltimos, 2MB dan kichik fayl tanlang.",
    errNetwork: "Server bilan bog'lanib bo'lmadi. Server ishlayotganiga ishonch hosil qiling.",
    errGeneric: "Xulosa yaratishda xatolik yuz berdi. Iltimos, qaytadan urinib ko'ring.",
    errEmpty: "Iltimos, xulosalash uchun matn kiriting yoki fayl yuklang.",
    copyFailed: "Xulosadan nusxa olib bo'lmadi."
  },
  ru: {
    brandName: "AI Суммаризатор Текста",
    brandBadge: "FastAPI • ИИ",
    heroTitle: "Превращайте длинные тексты в <span class=\"highlight\">точные выводы.</span>",
    heroSubtitle: "Суммаризируйте статьи, заметки и документы с помощью ИИ за секунды.",
    sourceText: "Исходный Текст",
    textareaPlaceholder: "Вставьте текст на русском, узбекском или английском языке (минимум 50 символов) или загрузите .txt файл ниже...",
    charsLabel: "симв.",
    wordsLabel: "слов",
    minThreshold: "Мин. 50 символов",
    dropzoneText: "<strong>Нажмите для загрузки</strong> или перетащите <strong>.txt</strong> файл",
    browseFile: "Выбрать файл",
    summaryDepth: "Глубина Резюме",
    short: "Краткий",
    shortSub: "~50 слов",
    medium: "Средний",
    mediumSub: "~150 слов",
    detailed: "Подробный",
    detailedSub: "~300 слов",
    summarizeBtn: "Суммаризировать",
    analyzingBtn: "Анализ текста...",
    clearBtn: "Очистить",
    aiSummary: "ИИ Резюме",
    copySummary: "Копировать",
    copied: "Скопировано!",
    keyTakeaways: "Главные Мысли",
    extractedKeywords: "Ключевые Слова",
    textAnalytics: "Аналитика Текста и Сжатие",
    originalText: "Исходный Текст",
    summaryCardTitle: "Резюме",
    estRead: "Время чт.",
    reductionSuffix: "слов сокращено",
    noReduction: "0% сжатия",
    footerText: "Создано на FastAPI • Hugging Face AI • Vanilla JavaScript • Открытый исходный код",
    errMinChars: "Пожалуйста, введите не менее 50 символов.",
    errMaxChars: "Текст превышает максимальную длину в 50 000 символов.",
    errInvalidFile: "Пожалуйста, выберите текстовый файл (.txt).",
    errFileTooLarge: "Файл слишком большой. Выберите файл размером менее 2 МБ.",
    errNetwork: "Не удалось подключиться к серверу. Убедитесь, что сервер запущен.",
    errGeneric: "Произошла ошибка при генерации резюме. Пожалуйста, попробуйте снова.",
    errEmpty: "Пожалуйста, введите текст или загрузите файл для суммаризации.",
    copyFailed: "Не удалось скопировать резюме в буфер обмена."
  }
};

const LANG_STORAGE_KEY = "ai_summarizer_lang";
let currentLang = "en";

export function getSavedLanguage() {
  const saved = localStorage.getItem(LANG_STORAGE_KEY);
  return (saved === "uz" || saved === "ru" || saved === "en") ? saved : "en";
}

export function getCurrentLanguage() {
  return currentLang;
}

export function setLanguage(lang) {
  if (lang !== "en" && lang !== "uz" && lang !== "ru") {
    lang = "en";
  }
  currentLang = lang;
  localStorage.setItem(LANG_STORAGE_KEY, lang);
  document.documentElement.setAttribute("lang", lang);
  applyTranslations(lang);
}

export function t(key) {
  const dict = TRANSLATIONS[currentLang] || TRANSLATIONS.en;
  return dict[key] || TRANSLATIONS.en[key] || key;
}

export function applyTranslations(lang) {
  const dict = TRANSLATIONS[lang] || TRANSLATIONS.en;

  // Header Brand
  const brandName = document.querySelector(".brand-name");
  if (brandName) brandName.textContent = dict.brandName;

  const brandBadge = document.querySelector(".brand-badge");
  if (brandBadge) brandBadge.textContent = dict.brandBadge;

  // Hero
  const heroTitle = document.querySelector(".hero-title");
  if (heroTitle) heroTitle.innerHTML = dict.heroTitle;

  const heroSubtitle = document.querySelector(".hero-subtitle");
  if (heroSubtitle) heroSubtitle.textContent = dict.heroSubtitle;

  // Input Card
  const sourceTextTitle = document.getElementById("sourceTextTitle");
  if (sourceTextTitle) sourceTextTitle.textContent = dict.sourceText;

  const inputText = document.getElementById("inputText");
  if (inputText) inputText.placeholder = dict.textareaPlaceholder;

  const charsLabel = document.getElementById("charsLabel");
  if (charsLabel) charsLabel.textContent = dict.charsLabel;

  const wordsLabel = document.getElementById("wordsLabel");
  if (wordsLabel) wordsLabel.textContent = dict.wordsLabel;

  const minThresholdText = document.getElementById("minThresholdText");
  if (minThresholdText) minThresholdText.textContent = dict.minThreshold;

  // Dropzone
  const dropzoneText = document.getElementById("dropzoneText");
  if (dropzoneText) dropzoneText.innerHTML = dict.dropzoneText;

  const browseFileBtn = document.querySelector(".file-browse-btn");
  if (browseFileBtn) browseFileBtn.textContent = dict.browseFile;

  // Summary Depth Options
  const summaryDepthLabel = document.getElementById("summaryDepthLabel");
  if (summaryDepthLabel) summaryDepthLabel.textContent = dict.summaryDepth;

  const labelShort = document.getElementById("labelShort");
  if (labelShort) labelShort.textContent = dict.short;
  const subShort = document.getElementById("subShort");
  if (subShort) subShort.textContent = dict.shortSub;

  const labelMedium = document.getElementById("labelMedium");
  if (labelMedium) labelMedium.textContent = dict.medium;
  const subMedium = document.getElementById("subMedium");
  if (subMedium) subMedium.textContent = dict.mediumSub;

  const labelDetailed = document.getElementById("labelDetailed");
  if (labelDetailed) labelDetailed.textContent = dict.detailed;
  const subDetailed = document.getElementById("subDetailed");
  if (subDetailed) subDetailed.textContent = dict.detailedSub;

  // Actions
  const summarizeBtnText = document.getElementById("summarizeBtnText");
  if (summarizeBtnText && !document.getElementById("summarizeBtn")?.disabled) {
    summarizeBtnText.textContent = dict.summarizeBtn;
  }
  const clearBtnText = document.getElementById("clearBtnText");
  if (clearBtnText) clearBtnText.textContent = dict.clearBtn;

  // Results Section
  const aiSummaryTitle = document.getElementById("aiSummaryTitle");
  if (aiSummaryTitle) aiSummaryTitle.textContent = dict.aiSummary;

  const copyBtnText = document.getElementById("copyBtnText");
  if (copyBtnText && !copyBtnText.parentElement.classList.contains("copied")) {
    copyBtnText.textContent = dict.copySummary;
  }

  const keyTakeawaysTitle = document.getElementById("keyTakeawaysTitle");
  if (keyTakeawaysTitle) keyTakeawaysTitle.textContent = dict.keyTakeaways;

  const extractedKeywordsTitle = document.getElementById("extractedKeywordsTitle");
  if (extractedKeywordsTitle) extractedKeywordsTitle.textContent = dict.extractedKeywords;

  const textAnalyticsTitle = document.getElementById("textAnalyticsTitle");
  if (textAnalyticsTitle) textAnalyticsTitle.textContent = dict.textAnalytics;

  const origStatsTitle = document.getElementById("origStatsTitle");
  if (origStatsTitle) origStatsTitle.textContent = dict.originalText;

  const summStatsTitle = document.getElementById("summStatsTitle");
  if (summStatsTitle) summStatsTitle.textContent = dict.summaryCardTitle;

  const origWordsLabel = document.getElementById("origWordsLabel");
  if (origWordsLabel) origWordsLabel.textContent = dict.wordsLabel;
  const origCharsLabel = document.getElementById("origCharsLabel");
  if (origCharsLabel) origCharsLabel.textContent = dict.charsLabel;
  const origReadLabel = document.getElementById("origReadLabel");
  if (origReadLabel) origReadLabel.textContent = dict.estRead;

  const summWordsLabel = document.getElementById("summWordsLabel");
  if (summWordsLabel) summWordsLabel.textContent = dict.wordsLabel;
  const summCharsLabel = document.getElementById("summCharsLabel");
  if (summCharsLabel) summCharsLabel.textContent = dict.charsLabel;
  const summReadLabel = document.getElementById("summReadLabel");
  if (summReadLabel) summReadLabel.textContent = dict.estRead;

  // Footer
  const footerText = document.querySelector(".site-footer p");
  if (footerText) footerText.textContent = dict.footerText;

  // Update active state in language selector buttons
  document.querySelectorAll(".lang-btn").forEach(btn => {
    if (btn.getAttribute("data-lang") === lang) {
      btn.classList.add("active");
    } else {
      btn.classList.remove("active");
    }
  });
}
