import type { Config } from "tailwindcss";

const config: Config = {
  content: [
    "./app/**/*.{ts,tsx}",
    "./components/**/*.{ts,tsx}",
    "./lib/**/*.{ts,tsx}"
  ],
  theme: {
    extend: {
      colors: {
        brand: {
          50: "#f1f7f9",
          100: "#dcecf1",
          500: "#1d5f74",
          700: "#11465b",
          900: "#0b2a39"
        }
      },
      boxShadow: {
        panel: "0 8px 24px rgba(8, 24, 32, 0.08)"
      }
    }
  },
  plugins: []
};

export default config;
