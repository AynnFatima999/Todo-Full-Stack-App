import { createAuthClient } from "better-auth/client";

// Initialize the Better Auth client
export const authClient = createAuthClient({
  baseURL: process.env.NEXT_PUBLIC_BACKEND_URL || "http://localhost:8000",
  // Add any additional client configuration here
});

export const { signIn, signUp, signOut, getSession } = authClient;