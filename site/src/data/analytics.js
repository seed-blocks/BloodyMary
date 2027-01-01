// Google Analytics, and all that may speak with it. Put the measurement id here; without one nothing is loaded and the security policy stays shut.
export const id = "G-MH31R2SWSZ";

/** Where analytics stays switched off until somebody agrees: the European Economic Area, the United Kingdom and Switzerland. */
export const ask = ["AT", "BE", "BG", "HR", "CY", "CZ", "DK", "EE", "FI", "FR", "DE", "GR", "HU", "IS", "IE", "IT", "LV", "LI", "LT", "LU", "MT", "NL", "NO", "PL", "PT", "RO", "SK", "SI", "ES", "SE", "GB", "CH"];

/** What the security policy opens for it. site/make.py reads this. */
export const sources = {
  script: ["https://www.googletagmanager.com"],
  connect: ["https://www.googletagmanager.com", "https://*.google-analytics.com", "https://*.analytics.google.com"],
  img: ["https://www.googletagmanager.com", "https://*.google-analytics.com"],
};

/** The line about it in the footer. */
export const privacy = id
  ? "This site counts visits with Google Analytics, without advertising. In the EEA, the United Kingdom and Switzerland it sets no cookies."
  : "";
