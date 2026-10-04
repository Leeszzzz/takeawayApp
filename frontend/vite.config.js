import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
import axios from 'axios'
// https://vite.dev/config/
export default defineConfig({
  plugins: [vue()],
  server: {
    host: '0.0.0.0',
    proxy: {
      '/order': { target: 'http://localhost:8000', changeOrigin: true },
      '/dish': { target: 'http://localhost:8000', changeOrigin: true },
      '/merchant': { target: 'http://localhost:8000', changeOrigin: true },
      '/classification': { target: 'http://localhost:8000', changeOrigin: true },
      '/user': { target: 'http://localhost:8000', changeOrigin: true },
      '/images': { target: 'http://localhost:8000', changeOrigin: true },
      '/agent': { target: 'http://localhost:8000', changeOrigin: true },
      '/chat': { target: 'http://localhost:8000', changeOrigin: true },
    }
  }
})
