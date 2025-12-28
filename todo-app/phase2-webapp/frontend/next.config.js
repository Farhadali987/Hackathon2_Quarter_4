// next.config.js
/** @type {import('next').NextConfig} */
const nextConfig = {
  output: 'export', // Export as a static site
  trailingSlash: true, // Always add trailing slash to URLs
  images: {
    unoptimized: true // Required for export
  },
  env: {
    BACKEND_API_URL: process.env.BACKEND_API_URL || 'http://localhost:8000/api/v1',
  }
}

module.exports = nextConfig