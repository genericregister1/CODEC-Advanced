import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

// In dev (npm run dev) we proxy /api to the local backend.
// In Docker, nginx serves the build and proxies /api to the backend container.
export default defineConfig({
  plugins: [react()],
  server: {
    host: true,
    port: 5173,
    proxy: {
      "/api": {
        target: "http://localhost:4000",
        changeOrigin: true,
      },
    },
  },
});
