import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';
import path from 'path';

export default defineConfig({
  plugins: [react()],
  server: {
    watch: {
      ignored: ['**/node_modules/**', '**/.git/**', '**/assets/**'],
    },
  },
  resolve: {
    dedupe: ['three'],
    alias: {
      '@': path.resolve(__dirname, './src'),
      '@engine': path.resolve(__dirname, './src/engine'),
    },
  },
  build: {
    // O chunk vendor-three (~690 kB) é carregado de forma assíncrona via React.lazy após o shell da UI
    chunkSizeWarningLimit: 750,
    rollupOptions: {
      output: {
        manualChunks(id: string) {
          const normalizedId = id.replace(/\\/g, '/');
          if (!normalizedId.includes('/node_modules/')) return;
          if (normalizedId.includes('/node_modules/three/')) {
            return 'vendor-three';
          }
          if (
            normalizedId.includes('/node_modules/@react-three/fiber/') ||
            normalizedId.includes('/node_modules/@react-three/drei/') ||
            normalizedId.includes('/node_modules/three-stdlib/') ||
            normalizedId.includes('/node_modules/three-mesh-bvh/')
          ) {
            return 'vendor-r3f';
          }
          if (
            normalizedId.includes('/node_modules/react/') ||
            normalizedId.includes('/node_modules/react-dom/') ||
            normalizedId.includes('/node_modules/zustand/') ||
            normalizedId.includes('/node_modules/lucide-react/')
          ) {
            return 'vendor-react';
          }
        },
      },
    },
  },
  test: {
    globals: true,
    environment: 'jsdom',
    setupFiles: [],
  },
});
