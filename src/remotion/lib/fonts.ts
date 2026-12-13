/**
 * Platform serif fallback for hook overlays. Original WOFF/TTF assets were not included in the supplied export.
 */
export const NOTO_SERIF_FONT_FAMILY = "Noto Serif";

export const notoSerifFontFace = `
/* Font assets are optional; use the platform serif fallback when absent. */
`;

/** System sans fallback for the "pill" hook style. */
export const MONTSERRAT_FONT_FAMILY = "Montserrat";

export const montserratFontFace = `
/* system sans fallback */
`;

/** System display-sans fallback for the condensed hook typeface. */
export const ANTON_FONT_FAMILY = "Impact";

export const antonFontFace = `
/* system sans fallback */
`;

/**
 * Hook typefaces: CSS family + share of the 90% box width used as font size.
 * Must mirror hooks.py HOOK_FONTS.
 */
export const HOOK_FONTS: Record<string, { family: string; weight: number; factor: number }> = {
  montserrat: { family: `'${MONTSERRAT_FONT_FAMILY}', Arial, sans-serif`, weight: 800, factor: 0.064 },
  anton: { family: `'${ANTON_FONT_FAMILY}', 'Arial Black', sans-serif`, weight: 400, factor: 0.08 },
  serif: { family: `'${NOTO_SERIF_FONT_FAMILY}', Georgia, serif`, weight: 700, factor: 0.05 },
};

/**
 * Map of subtitle font families to their CSS-safe names.
 * These match the options available in SubtitleModal.jsx.
 */
export const SUBTITLE_FONTS: Record<string, string> = {
  Verdana: "Verdana, Geneva, sans-serif",
  Arial: "Arial, Helvetica, sans-serif",
  Impact: "Impact, Haettenschweiler, sans-serif",
  Helvetica: "Helvetica, Arial, sans-serif",
  Georgia: "Georgia, 'Times New Roman', serif",
  "Courier New": "'Courier New', Courier, monospace",
  Anton: `'${ANTON_FONT_FAMILY}', 'Arial Black', sans-serif`,
  "Montserrat ExtraBold": `'${MONTSERRAT_FONT_FAMILY}', Arial, sans-serif`,
};

export function getFontStack(fontFamily: string): string {
  return SUBTITLE_FONTS[fontFamily] ?? fontFamily;
}
