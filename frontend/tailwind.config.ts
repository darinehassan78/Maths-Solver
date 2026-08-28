import type { Config } from "tailwindcss";

const config: Config = {
  content: ["./src/**/*.{js,ts,jsx,tsx,mdx}"],
  theme: {
    extend: {
      colors: {
        brand: {
          50: "#eef4ff",
          100: "#d9e6ff",
          200: "#b9d1ff",
          300: "#8bb2ff",
          400: "#5c8dff",
          500: "#3466ff",
          600: "#1d47f0",
          700: "#1937c4",
          800: "#1a319b",
          900: "#1a2e79",
        },
        // Maths Notes Creator palette: bold, colourful, "premium
        // study-notes" feel — separate from the Maths Tutor's calmer
        // `brand` palette on purpose (different agent, different mood).
        notes: {
          pink: "#ff3d9a",
          magenta: "#d6006f",
          blue: "#1e6bff",
          yellow: "#ffd23f",
          lime: "#7ed957",
          purple: "#8b5cf6",
          orange: "#ff7a29",
          ink: "#1b1530",
          paper: "#fffdf7",
        },
      },
      fontFamily: {
        hand: ["var(--font-hand)", "cursive"],
      },
    },
  },
  plugins: [],
};
export default config;
