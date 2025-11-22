import { useEffect, useState } from 'react'
import {
  Typography,
  Card,
  CardContent,
  Grid,
  Button,
  Chip,
  Box,
  Alert,
} from '@mui/material'
import { useNavigate } from 'react-router-dom'
import api from '../services/api'
import { format } from 'date-fns'
import ChatIcon from '@mui/icons-material/Chat'

interface Match {
  id: number
  match_score: number
  match_type: string
  status: string
  seeker_pnr: {
    origin_airport: string
    destination_airport: string
    departure_date: string
    flight_number: string | null
  }
  helper_pnr: {
    origin_airport: string
    destination_airport: string
    departure_date: string
    flight_number: string | null
  }
}

export default function Matches() {
  const [matches, setMatches] = useState<Match[]>([])
  const navigate = useNavigate()

  useEffect(() => {
    fetchMatches()
  }, [])

  const fetchMatches = async () => {
    try {
      const response = await api.get('/matches')
      setMatches(response.data)
    } catch (error) {
      console.error('Failed to fetch matches:', error)
    }
  }

  const handleAccept = async (matchId: number) => {
    try {
      await api.post(`/matches/${matchId}/accept`, { match_id: matchId, accept: true })
      fetchMatches()
    } catch (error) {
      console.error('Failed to accept match:', error)
    }
  }

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'accepted':
        return 'success'
      case 'completed':
        return 'info'
      case 'cancelled':
        return 'error'
      default:
        return 'warning'
    }
  }

  return (
    <Box>
      <Typography variant="h4" gutterBottom>
        Matches
      </Typography>
      {matches.length === 0 ? (
        <Alert severity="info" sx={{ mt: 2 }}>
          No matches found. Add PNRs to find travel companions!
        </Alert>
      ) : (
        <Grid container spacing={3} sx={{ mt: 2 }}>
          {matches.map((match) => (
            <Grid item xs={12} md={6} key={match.id}>
              <Card>
                <CardContent>
                  <Box display="flex" justifyContent="space-between" alignItems="start" mb={2}>
                    <Typography variant="h6">
                      {match.seeker_pnr.origin_airport} → {match.seeker_pnr.destination_airport}
                    </Typography>
                    <Chip
                      label={match.status}
                      color={getStatusColor(match.status) as any}
                      size="small"
                    />
                  </Box>
                  <Typography variant="body2" color="text.secondary" gutterBottom>
                    Match Score: {match.match_score} | Type: {match.match_type}
                  </Typography>
                  <Typography variant="body2" gutterBottom>
                    Date: {format(new Date(match.seeker_pnr.departure_date), 'MMM dd, yyyy')}
                  </Typography>
                  {match.seeker_pnr.flight_number && (
                    <Typography variant="body2" color="text.secondary">
                      Flight: {match.seeker_pnr.flight_number}
                    </Typography>
                  )}
                  <Box mt={2} display="flex" gap={1}>
                    {match.status === 'pending' && (
                      <Button
                        variant="contained"
                        size="small"
                        onClick={() => handleAccept(match.id)}
                      >
                        Accept
                      </Button>
                    )}
                    {match.status === 'accepted' && (
                      <Button
                        variant="outlined"
                        size="small"
                        startIcon={<ChatIcon />}
                        onClick={() => navigate(`/chat/${match.id}`)}
                      >
                        Chat
                      </Button>
                    )}
                  </Box>
                </CardContent>
              </Card>
            </Grid>
          ))}
        </Grid>
      )}
    </Box>
  )
}

