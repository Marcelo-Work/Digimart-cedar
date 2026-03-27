import { defineConfig } from 'vite'
import { svelte } from '@sveltejs/vite-plugin-svelte'

export default defineConfig({
  plugins: [svelte()],
  server: {
    port: 5173,
    host: true,
    proxy: {
      '/api': 'http://backend:3000',
      '/health': 'http://backend:3000',
      '/media': 'http://backend:3000'
    }
  },
  build: {
    outDir: 'dist',
    sourcemap: false
  }
})