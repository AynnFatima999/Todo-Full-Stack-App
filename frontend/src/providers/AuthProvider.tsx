'use client';

import { createContext, useContext, useEffect, useState, ReactNode } from 'react';
import { getSession, signOut } from '@/lib/better-auth-client';
import { getAuthToken, isAuthenticated as isAuthTokenValid } from '@/app/lib/auth';

interface AuthContextType {
  user: any | null;
  loading: boolean;
  signIn: (credentials: { email: string; password: string }) => Promise<any>;
  signUp: (credentials: { email: string; password: string; name: string }) => Promise<any>;
  logout: () => Promise<void>;
  isAuthenticated: boolean;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

interface AuthProviderProps {
  children: ReactNode;
}

export function AuthProvider({ children }: AuthProviderProps) {
  const [user, setUser] = useState<any | null>(null);
  const [loading, setLoading] = useState(true);
  const [isAuthenticated, setIsAuthenticated] = useState(false);

  // Check session status on mount
  useEffect(() => {
    const checkAuthStatus = async () => {
      try {
        // Check if we have a stored token and it's valid
        const tokenExists = getAuthToken();
        const tokenValid = isAuthTokenValid();

        if (tokenExists && tokenValid) {
          // Try to get the session from the token
          const sessionData = await getSession();
          if (sessionData?.user) {
            setUser(sessionData.user);
            setIsAuthenticated(true);
          } else {
            // Token exists but session is invalid, so clear it
            localStorage.removeItem('better_auth_token');
            setIsAuthenticated(false);
          }
        } else {
          setIsAuthenticated(false);
        }
      } catch (error) {
        console.error('Error checking auth status:', error);
        setIsAuthenticated(false);
      } finally {
        setLoading(false);
      }
    };

    checkAuthStatus();
  }, []);

  const signIn = async (credentials: { email: string; password: string }) => {
    try {
      const response = await fetch('/api/auth/login', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(credentials),
      });

      const data = await response.json();

      if (response.ok) {
        // Store the token from the response
        if (data.access_token) {
          localStorage.setItem('better_auth_token', data.access_token);
          setUser(data.user);
          setIsAuthenticated(true);
        }
        return { success: true, user: data.user };
      } else {
        return { success: false, error: data.detail || 'Login failed' };
      }
    } catch (error) {
      console.error('Sign in error:', error);
      return { success: false, error: 'Network error occurred' };
    }
  };

  const signUp = async (credentials: { email: string; password: string; name: string }) => {
    try {
      const response = await fetch('/api/auth/register', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(credentials),
      });

      const data = await response.json();

      if (response.ok) {
        // Store the token from the response if registration includes auto-login
        if (data.access_token) {
          localStorage.setItem('better_auth_token', data.access_token);
          setUser(data);
          setIsAuthenticated(true);
        }
        return { success: true, user: data };
      } else {
        return { success: false, error: data.detail || 'Registration failed' };
      }
    } catch (error) {
      console.error('Sign up error:', error);
      return { success: false, error: 'Network error occurred' };
    }
  };

  const logout = async () => {
    try {
      // Call backend logout endpoint if available
      await fetch('/api/auth/logout', {
        method: 'POST',
        headers: {
          'Authorization': `Bearer ${getAuthToken()}`
        }
      }).catch(() => {}); // Ignore errors during logout

      // Clear local storage
      localStorage.removeItem('better_auth_token');

      // Update state
      setUser(null);
      setIsAuthenticated(false);

      // Redirect to login page
      if (typeof window !== 'undefined') {
        window.location.href = '/login';
      }
    } catch (error) {
      console.error('Logout error:', error);
    }
  };

  const value = {
    user,
    loading,
    signIn,
    signUp,
    logout,
    isAuthenticated,
  };

  return (
    <AuthContext.Provider value={value}>
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  const context = useContext(AuthContext);
  if (context === undefined) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;