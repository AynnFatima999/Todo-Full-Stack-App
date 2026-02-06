import { AUTH_CONFIG } from '@/lib/auth-config';

// Store the auth token from Better Auth
export const setAuthToken = (token: string): void => {
  if (typeof window !== 'undefined') {
    localStorage.setItem(AUTH_CONFIG.TOKEN_STORAGE_KEY, token);
  }
};

// Get the auth token
export const getAuthToken = (): string | null => {
  if (typeof window !== 'undefined') {
    return localStorage.getItem(AUTH_CONFIG.TOKEN_STORAGE_KEY);
  }
  return null;
};

// Remove the auth token (logout)
export const removeAuthToken = (): void => {
  if (typeof window !== 'undefined') {
    localStorage.removeItem(AUTH_CONFIG.TOKEN_STORAGE_KEY);
  }
};

// Logout function that combines removing token and redirecting
export const logout = async (): Promise<void> => {
  removeAuthToken();
  if (typeof window !== 'undefined') {
    window.location.href = '/login'; // Redirect to login page
  }
};

// Check if user is authenticated
export const isAuthenticated = (): boolean => {
  const token = getAuthToken();
  return !!token && !isTokenExpired(token);
};

// Decode JWT token to get user info
export const decodeToken = (token: string): any | null => {
  try {
    const base64Url = token.split('.')[1];
    const base64 = base64Url.replace(/-/g, '+').replace(/_/g, '/');
    const jsonPayload = decodeURIComponent(
      atob(base64)
        .split('')
        .map((c) => '%' + ('00' + c.charCodeAt(0).toString(16)).slice(-2))
        .join('')
    );

    return JSON.parse(jsonPayload);
  } catch (error) {
    console.error('Error decoding token:', error);
    return null;
  }
};

// Get user info from token
export const getCurrentUserFromToken = () => {
  const token = getAuthToken();
  if (token) {
    return decodeToken(token);
  }
  return null;
};

// Validate token expiration
export const isTokenExpired = (token: string): boolean => {
  const decoded = decodeToken(token);
  if (decoded && decoded.exp) {
    const currentTime = Math.floor(Date.now() / 1000);
    return decoded.exp < currentTime;
  }
  return true; // Consider expired if no exp field
};