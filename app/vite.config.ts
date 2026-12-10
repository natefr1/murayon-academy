import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

// Tauri serves the built files; no CDN is ever used (Monaco is bundled locally).
export default defineConfig({
    plugins: [react()],
    clearScreen: false,
    server: { port: 1420, strictPort: true },
    build: { target: 'es2022', chunkSizeWarningLimit: 4000 },
});
