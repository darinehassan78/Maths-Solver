/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
};

// Static export lets the FastAPI backend serve the whole frontend as plain
// files (see backend/app/main.py + backend/build_exe.py), which is what
// makes the PyInstaller-built .exe a single process with nothing else to
// run. Opt-in only (`npm run build:exe`) so the normal `npm run build` /
// `next start` server build used for any other deployment is untouched.
if (process.env.BUILD_TARGET === "exe") {
  nextConfig.output = "export";
  nextConfig.images = { unoptimized: true };
  // Without this, export writes flat files like notes/foo.html, which
  // FastAPI's StaticFiles(html=True) can't map from a request for
  // /notes/foo (no extension). Trailing slashes make export write
  // notes/foo/index.html instead, which it resolves automatically.
  nextConfig.trailingSlash = true;
}

module.exports = nextConfig;
