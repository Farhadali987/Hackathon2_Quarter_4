// contexts/AuthContext.js
'use client';

import { createContext, useContext, useReducer, useEffect } from 'react';
import { authAPI } from '../services/api';

const AuthContext = createContext();

const initialState = {
  user: null,
  token: null,
  isAuthenticated: false,
  loading: true,
};

const authReducer = (state, action) => {
  switch (action.type) {
    case 'LOGIN_START':
      return { ...state, loading: true };
    case 'LOGIN_SUCCESS':
      return {
        ...state,
        user: action.payload.user,
        token: action.payload.token,
        isAuthenticated: true,
        loading: false,
      };
    case 'LOGIN_FAILURE':
      return {
        ...state,
        user: null,
        token: null,
        isAuthenticated: false,
        loading: false,
      };
    case 'LOGOUT':
      return {
        ...state,
        user: null,
        token: null,
        isAuthenticated: false,
        loading: false,
      };
    case 'SET_USER':
      return {
        ...state,
        user: action.payload,
        loading: false,
      };
    default:
      return state;
  }
};

export const AuthProvider = ({ children }) => {
  const [state, dispatch] = useReducer(authReducer, initialState);

  useEffect(() => {
    // Check if user is already logged in when app starts
    const token = localStorage.getItem('access_token');
    if (token) {
      // Verify token is still valid by fetching user profile
      authAPI.getProfile()
        .then(response => {
          if (response.data) {
            dispatch({
              type: 'LOGIN_SUCCESS',
              payload: {
                user: response.data,
                token: token,
              },
            });
          } else {
            dispatch({ type: 'LOGIN_FAILURE' });
          }
        })
        .catch(() => {
          dispatch({ type: 'LOGIN_FAILURE' });
        });
    } else {
      dispatch({ type: 'LOGIN_FAILURE' });
    }
  }, []);

  const login = async (email, password) => {
    dispatch({ type: 'LOGIN_START' });
    try {
      const response = await authAPI.login(email, password);
      const { access_token, user } = response.data;
      
      localStorage.setItem('access_token', access_token);
      
      dispatch({
        type: 'LOGIN_SUCCESS',
        payload: { user, token: access_token },
      });
      
      return { success: true };
    } catch (error) {
      console.error('Login error:', error);
      dispatch({ type: 'LOGIN_FAILURE' });
      return { success: false, error: error.response?.data?.detail || 'Login failed' };
    }
  };

  const logout = async () => {
    try {
      await authAPI.logout();
    } catch (error) {
      console.error('Logout error:', error);
      // Even if logout API fails, clear local storage
    } finally {
      localStorage.removeItem('access_token');
      localStorage.removeItem('refresh_token');
      dispatch({ type: 'LOGOUT' });
    }
  };

  const value = {
    ...state,
    login,
    logout,
    register: async (email, password) => {
      try {
        const response = await authAPI.register({ email, password });
        // After successful registration, we might want to navigate to sign in
        // but we'll leave navigation to the calling component to avoid router dependency
        return { success: true, data: response.data };
      } catch (error) {
        console.error('Registration error:', error);
        return { success: false, error: error.response?.data?.detail || 'Registration failed' };
      }
    },
    updateUserProfile: async (userData) => {
      try {
        const response = await authAPI.updateProfile(userData);
        // Update the user in the state
        dispatch({
          type: 'SET_USER',
          payload: response.data,
        });
        return { success: true, data: response.data };
      } catch (error) {
        console.error('Profile update error:', error);
        return { success: false, error: error.response?.data?.detail || 'Profile update failed' };
      }
    },
  };

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
};

export const useAuth = () => {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
};