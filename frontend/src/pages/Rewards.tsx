import { useEffect, useState } from 'react'
import {
  Typography,
  Grid,
  Card,
  CardContent,
  CardActions,
  Button,
  Box,
  Alert,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Paper,
} from '@mui/material'
import api from '../services/api'
import { format } from 'date-fns'
import { useAuth } from '../contexts/AuthContext'

interface Reward {
  id: number
  name: string
  points_required: number
  reward_type: string
  description: string | null
}

interface Transaction {
  id: number
  points: number
  transaction_type: string
  description: string | null
  created_at: string
}

export default function Rewards() {
  const { user } = useAuth()
  const [rewards, setRewards] = useState<Reward[]>([])
  const [transactions, setTransactions] = useState<Transaction[]>([])
  const [message, setMessage] = useState('')

  useEffect(() => {
    fetchRewards()
    fetchTransactions()
  }, [])

  const fetchRewards = async () => {
    try {
      const response = await api.get('/rewards/catalog')
      setRewards(response.data)
    } catch (error) {
      console.error('Failed to fetch rewards:', error)
    }
  }

  const fetchTransactions = async () => {
    try {
      const response = await api.get('/rewards/transactions')
      setTransactions(response.data)
    } catch (error) {
      console.error('Failed to fetch transactions:', error)
    }
  }

  const handleRedeem = async (rewardId: number) => {
    try {
      await api.post(`/rewards/redeem/${rewardId}`)
      setMessage('Reward redeemed successfully!')
      fetchRewards()
      fetchTransactions()
      setTimeout(() => setMessage(''), 3000)
    } catch (error: any) {
      setMessage(error.response?.data?.detail || 'Failed to redeem reward')
      setTimeout(() => setMessage(''), 3000)
    }
  }

  return (
    <Box>
      <Typography variant="h4" gutterBottom>
        Rewards
      </Typography>

      <Box mb={4}>
        <Typography variant="h6" gutterBottom>
          Your Points: {user?.points_balance || 0}
        </Typography>
        {message && (
          <Alert severity={message.includes('success') ? 'success' : 'error'} sx={{ mt: 2 }}>
            {message}
          </Alert>
        )}
      </Box>

      <Typography variant="h5" gutterBottom sx={{ mt: 4 }}>
        Available Rewards
      </Typography>
      <Grid container spacing={3} sx={{ mt: 1 }}>
        {rewards.map((reward) => (
          <Grid item xs={12} sm={6} md={4} key={reward.id}>
            <Card>
              <CardContent>
                <Typography variant="h6" gutterBottom>
                  {reward.name}
                </Typography>
                <Typography variant="body2" color="text.secondary" gutterBottom>
                  {reward.description}
                </Typography>
                <Typography variant="h5" color="primary" sx={{ mt: 2 }}>
                  {reward.points_required} points
                </Typography>
              </CardContent>
              <CardActions>
                <Button
                  variant="contained"
                  fullWidth
                  onClick={() => handleRedeem(reward.id)}
                  disabled={(user?.points_balance || 0) < reward.points_required}
                >
                  Redeem
                </Button>
              </CardActions>
            </Card>
          </Grid>
        ))}
      </Grid>

      <Typography variant="h5" gutterBottom sx={{ mt: 4 }}>
        Points History
      </Typography>
      <TableContainer component={Paper} sx={{ mt: 2 }}>
        <Table>
          <TableHead>
            <TableRow>
              <TableCell>Date</TableCell>
              <TableCell>Points</TableCell>
              <TableCell>Type</TableCell>
              <TableCell>Description</TableCell>
            </TableRow>
          </TableHead>
          <TableBody>
            {transactions.map((transaction) => (
              <TableRow key={transaction.id}>
                <TableCell>
                  {format(new Date(transaction.created_at), 'MMM dd, yyyy HH:mm')}
                </TableCell>
                <TableCell
                  sx={{
                    color: transaction.points > 0 ? 'success.main' : 'error.main',
                  }}
                >
                  {transaction.points > 0 ? '+' : ''}
                  {transaction.points}
                </TableCell>
                <TableCell>{transaction.transaction_type}</TableCell>
                <TableCell>{transaction.description}</TableCell>
              </TableRow>
            ))}
          </TableBody>
        </Table>
      </TableContainer>
    </Box>
  )
}

