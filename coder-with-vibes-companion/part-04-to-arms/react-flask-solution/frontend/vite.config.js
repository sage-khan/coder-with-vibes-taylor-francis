import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

// Small internal tool, no need for anything beyond the defaults plus a
// fixed dev port so the backend's CORS setup and the README's instructions
// stay predictable.
export default defineConfig({
  plugins: [react()],
  server: {
    host: "0.0.0.0",
    port: 5173,
  },
  preview: {
    host: "0.0.0.0",
    port: 4173,
  },
});
