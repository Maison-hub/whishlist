import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
import tailwindcss from '@tailwindcss/vite'
import path from 'path'


// https://vite.dev/config/
export default defineConfig({
    resolve: {
        alias: {
            '@': path.resolve(__dirname, './src')
        }
    },
    plugins: [vue(), tailwindcss()],
    server: {
        proxy: {
            '/api': {
                target: process.env.VITE_BACKEND_URL || 'http://localhost:5001',
                changeOrigin: true,
                secure:false
            }
        }
    }
})
