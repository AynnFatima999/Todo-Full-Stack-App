// Configuration for Better Auth integration

export const AUTH_CONFIG = {
  // Token expiry: 7 days as required by the spec
  TOKEN_EXPIRY_DAYS: 7,

  // Local storage key for storing auth tokens
  TOKEN_STORAGE_KEY: 'better_auth_token',

  // Session refresh interval (in milliseconds) - refresh 1 hour before expiry
  SESSION_REFRESH_INTERVAL: 6 * 24 * 60 * 60 * 1000, // 6 days

  // Backend API URL
  BACKEND_API_URL: process.env.NEXT_PUBLIC_BACKEND_URL || "http://localhost:8000/api/v1",
} as const;