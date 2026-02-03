/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
  // Note: We're connecting directly to the FastAPI backend from the frontend
  // No need for API rewrites since we're using NEXT_PUBLIC_API_URL
};

module.exports = nextConfig;