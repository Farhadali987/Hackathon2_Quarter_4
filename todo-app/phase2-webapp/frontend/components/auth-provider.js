// This file is deprecated - we're now using direct FastAPI JWT authentication
// The useAuth hook in hooks/useAuth.ts handles all authentication
// No provider component is needed

export function AuthProvider({ children }) {
  return children;
}