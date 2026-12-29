import { Easing } from "remotion";
import { loadFont as loadGalada } from "@remotion/google-fonts/Galada";
import { loadFont as loadCormorant } from "@remotion/google-fonts/Cormorant";
import { loadFont as loadHind } from "@remotion/google-fonts/HindSiliguri";

export const FPS = 30;
export const WIDTH = 1080;
export const HEIGHT = 1350;

/** Festive palette: sindoor, shankha, marigold, dhak-skin + one AI accent (electric blue). */
export const colors = {
  night: "#070818",
  indigo: "#1B1747",
  faint: "#2E3370",
  ai: "#5E8BFF",
  aiCore: "#B9CCFF",
  gold: "#F2C14E",
  marigold: "#FF9F1C",
  sindoor: "#D7263D",
  shankha: "#FBF6EC",
  cream: "#F3E3C3",
};

export const fonts = {
  bengali: loadGalada("normal", {
    weights: ["400"],
    subsets: ["bengali", "latin"],
  }).fontFamily,
  serif: loadCormorant("italic", {
    weights: ["500", "600"],
    subsets: ["latin"],
  }).fontFamily,
  serifUpright: loadCormorant("normal", {
    weights: ["500", "600"],
    subsets: ["latin"],
  }).fontFamily,
  /** UI / AI-interface text, Bengali + Latin */
  ui: loadHind("normal", {
    weights: ["400", "500", "600"],
    subsets: ["bengali", "latin"],
  }).fontFamily,
};

export const ease = {
  out: Easing.bezier(0.16, 1, 0.3, 1),
  inOut: Easing.bezier(0.65, 0, 0.35, 1),
};

export const clamp = {
  extrapolateLeft: "clamp",
  extrapolateRight: "clamp",
} as const;
