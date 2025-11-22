import { useEffect, useState } from 'react'
import {
  Typography,
  Grid,
  Card,
  CardContent,
  Box,
  Button,
} from '@mui/material'
import { useNavigate } from 'react-router-dom'
import api from '../services/api'
import FlightIcon from '@mui/icons-material/Flight'
import PeopleIcon from '@mui/icons-material/People'
import CardGiftcardIcon from '@mui/icons-material/CardGiftcard'

interface Stats {
  total_pnrs: number
  active_matches: number
  points_balance: number
}

export default function Dashboard() {
  const [stats, setStats] = useState<Stats>({
    total_pnrs: 0,
    active_matches: 0,
    points_balance: 0,
  })
  const navigate = useNavigate()

  useEffect(() => {
    fetchStats()
  }, [])

  const fetchStats = async () => {
    try {
      const [pnrsRes, matchesRes] = await Promise.all([
        api.get('/pnrs'),
        api.get('/matches'),
      ])
      setStats({
        total_pnrs: pnrsRes.data.length,
        active_matches: matchesRes.data.filter((m: any) => m.status === 'accepted').length,
        points_balance: 0, // Will be from user context
      })
    } catch (error) {
      console.error('Failed to fetch stats:', error)
    }
  }

  return (
    <Box>
      <Typography variant="h4" gutterBottom>
        Dashboard
      </Typography>
      <Grid container spacing={3} sx={{ mt: 2 }}>
        <Grid item xs={12} sm={4}>
          <Card>
            <CardContent>
              <Box display="flex" alignItems="center" justifyContent="space-between">
                <Box>
                  <Typography color="textSecondary" gutterBottom>
                    My PNRs
                  </Typography>
                  <Typography variant="h4">{stats.total_pnrs}</Typography>
                </Box>
                <FlightIcon sx={{ fontSize: 40, color: 'primary.main' }} />
              </Box>
              <Button
                variant="outlined"
                size="small"
                sx={{ mt: 2 }}
                onClick={() => navigate('/pnrs')}
              >
                Manage PNRs
              </Button>
            </CardContent>
          </Card>
        </Grid>
        <Grid item xs={12} sm={4}>
          <Card>
            <CardContent>
              <Box display="flex" alignItems="center" justifyContent="space-between">
                <Box>
                  <Typography color="textSecondary" gutterBottom>
                    Active Matches
                  </Typography>
                  <Typography variant="h4">{stats.active_matches}</Typography>
                </Box>
                <PeopleIcon sx={{ fontSize: 40, color: 'success.main' }} />
              </Box>
              <Button
                variant="outlined"
                size="small"
                sx={{ mt: 2 }}
                onClick={() => navigate('/matches')}
              >
                View Matches
              </Button>
            </CardContent>
          </Card>
        </Grid>
        <Grid item xs={12} sm={4}>
          <Card>
            <CardContent>
              <Box display="flex" alignItems="center" justifyContent="space-between">
                <Box>
                  <Typography color="textSecondary" gutterBottom>
                    Points Balance
                  </Typography>
                  <Typography variant="h4">{stats.points_balance}</Typography>
                </Box>
                <CardGiftcardIcon sx={{ fontSize: 40, color: 'warning.main' }} />
              </Box>
              <Button
                variant="outlined"
                size="small"
                sx={{ mt: 2 }}
                onClick={() => navigate('/rewards')}
              >
                Redeem Rewards
              </Button>
            </CardContent>
          </Card>
        </Grid>
      </Grid>
    </Box>
  )
}

