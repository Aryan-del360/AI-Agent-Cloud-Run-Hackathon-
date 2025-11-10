/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
  swcMinify: true,
  env: {
    // Use NEXT_PUBLIC_ prefix for variables that will be available in browser
    NEXT_PUBLIC_API_BASE_URL: process.env.NEXT_PUBLIC_API_BASE_URL || 'https://<your-cloud-run-host-prefix>.run.app'
  }
}

module.exports = nextConfig
