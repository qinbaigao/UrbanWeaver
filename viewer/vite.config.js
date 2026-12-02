import { defineConfig } from "vite";
import { resolve } from "node:path";

export default defineConfig({
  base: "/",
  build: {
    outDir: resolve(import.meta.dirname, "../src/urbanweaver/viewer_static"),
    emptyOutDir: true,
    sourcemap: false,
  },
});
