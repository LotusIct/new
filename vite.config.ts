import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// Historical public media is preserved in Git but not published by this build.
export default defineConfig({
  plugins: [react()],
  publicDir: false,
  build: { sourcemap: false },
})
