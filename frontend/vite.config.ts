import react from "@vitejs/plugin-react";
import { defineConfig } from "vite";

export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    strictPort: true,
    proxy: {
      // 本番の Caddy と同じく、画面と API を同じドメインに見せる
      "/api/": "http://127.0.0.1:8000",
    },
  },
});
