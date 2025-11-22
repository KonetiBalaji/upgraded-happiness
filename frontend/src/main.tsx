/**
 * Application Entry Point
 * 
 * This is the main entry point for the FlightBuddy React application.
 * Sets up React, Material-UI theme, routing, and renders the root App component.
 */

import React from 'react'
import ReactDOM from 'react-dom/client'
import { BrowserRouter } from 'react-router-dom'
import { ThemeProvider, createTheme } from '@mui/material/styles'
import CssBaseline from '@mui/material/CssBaseline'
import App from './App'

// Material-UI theme configuration
// Defines the color palette and styling for the entire application
const theme = createTheme({
  palette: {
    primary: {
      main: '#1976d2', // Primary blue color
    },
    secondary: {
      main: '#dc004e', // Secondary pink/red color
    },
  },
})

// Render the React application
ReactDOM.createRoot(document.getElementById('root')!).render(
  <React.StrictMode>
    {/* ThemeProvider applies Material-UI theme to all child components */}
    <ThemeProvider theme={theme}>
      {/* CssBaseline provides consistent CSS reset across browsers */}
      <CssBaseline />
      {/* BrowserRouter enables client-side routing */}
      <BrowserRouter>
        <App />
      </BrowserRouter>
    </ThemeProvider>
  </React.StrictMode>,
)

