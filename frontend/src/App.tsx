/**
 * FlightBuddy Main Application Component
 * 
 * This is the root component that sets up routing and authentication context.
 * Defines all application routes including public (login/register) and protected routes.
 */

import { Routes, Route, Navigate } from 'react-router-dom'
import { AuthProvider } from './contexts/AuthContext'
import Login from './pages/Login'
import Register from './pages/Register'
import Dashboard from './pages/Dashboard'
import PNRManagement from './pages/PNRManagement'
import Matches from './pages/Matches'
import Chat from './pages/Chat'
import Rewards from './pages/Rewards'
import PrivateRoute from './components/PrivateRoute'
import Layout from './components/Layout'

function App() {
  return (
    // AuthProvider wraps the entire app to provide authentication context
    <AuthProvider>
      <Routes>
        {/* Public routes - accessible without authentication */}
        <Route path="/login" element={<Login />} />
        <Route path="/register" element={<Register />} />
        
        {/* Protected routes - require authentication via PrivateRoute */}
        <Route
          path="/"
          element={
            <PrivateRoute>
              <Layout />
            </PrivateRoute>
          }
        >
          {/* Nested routes within Layout component */}
          <Route index element={<Dashboard />} /> {/* Home/Dashboard page */}
          <Route path="pnrs" element={<PNRManagement />} /> {/* PNR management page */}
          <Route path="matches" element={<Matches />} /> {/* Matches listing page */}
          <Route path="chat/:matchId" element={<Chat />} /> {/* Chat page with match ID parameter */}
          <Route path="rewards" element={<Rewards />} /> {/* Rewards page */}
        </Route>
        
        {/* Catch-all route - redirects unknown paths to home */}
        <Route path="*" element={<Navigate to="/" replace />} />
      </Routes>
    </AuthProvider>
  )
}

export default App

