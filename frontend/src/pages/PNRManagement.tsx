import { useEffect, useState } from 'react'
import {
  Typography,
  Button,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Paper,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions,
  TextField,
  Box,
  Alert,
  IconButton,
} from '@mui/material'
import AddIcon from '@mui/icons-material/Add'
import DeleteIcon from '@mui/icons-material/Delete'
import api from '../services/api'
import { format } from 'date-fns'

interface PNR {
  id: number
  pnr_number: string
  origin_airport: string
  destination_airport: string
  departure_date: string
  flight_number: string | null
  verified_status: string
}

export default function PNRManagement() {
  const [pnrs, setPnrs] = useState<PNR[]>([])
  const [open, setOpen] = useState(false)
  const [error, setError] = useState('')
  const [formData, setFormData] = useState({
    pnr_number: '',
    origin_airport: '',
    destination_airport: '',
    departure_date: '',
    flight_number: '',
    airline_code: '',
  })

  useEffect(() => {
    fetchPnrs()
  }, [])

  const fetchPnrs = async () => {
    try {
      const response = await api.get('/pnrs')
      setPnrs(response.data)
    } catch (error) {
      console.error('Failed to fetch PNRs:', error)
    }
  }

  const handleSubmit = async () => {
    setError('')
    try {
      await api.post('/pnrs', {
        ...formData,
        departure_date: formData.departure_date,
      })
      setOpen(false)
      setFormData({
        pnr_number: '',
        origin_airport: '',
        destination_airport: '',
        departure_date: '',
        flight_number: '',
        airline_code: '',
      })
      fetchPnrs()
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Failed to add PNR')
    }
  }

  const handleDelete = async (id: number) => {
    if (window.confirm('Are you sure you want to delete this PNR?')) {
      try {
        await api.delete(`/pnrs/${id}`)
        fetchPnrs()
      } catch (error) {
        console.error('Failed to delete PNR:', error)
      }
    }
  }

  return (
    <Box>
      <Box display="flex" justifyContent="space-between" alignItems="center" mb={3}>
        <Typography variant="h4">My PNRs</Typography>
        <Button
          variant="contained"
          startIcon={<AddIcon />}
          onClick={() => setOpen(true)}
        >
          Add PNR
        </Button>
      </Box>

      <TableContainer component={Paper}>
        <Table>
          <TableHead>
            <TableRow>
              <TableCell>PNR Number</TableCell>
              <TableCell>Origin</TableCell>
              <TableCell>Destination</TableCell>
              <TableCell>Departure Date</TableCell>
              <TableCell>Flight Number</TableCell>
              <TableCell>Status</TableCell>
              <TableCell>Actions</TableCell>
            </TableRow>
          </TableHead>
          <TableBody>
            {pnrs.map((pnr) => (
              <TableRow key={pnr.id}>
                <TableCell>{pnr.pnr_number}</TableCell>
                <TableCell>{pnr.origin_airport}</TableCell>
                <TableCell>{pnr.destination_airport}</TableCell>
                <TableCell>
                  {format(new Date(pnr.departure_date), 'MMM dd, yyyy')}
                </TableCell>
                <TableCell>{pnr.flight_number || 'N/A'}</TableCell>
                <TableCell>{pnr.verified_status}</TableCell>
                <TableCell>
                  <IconButton
                    color="error"
                    size="small"
                    onClick={() => handleDelete(pnr.id)}
                  >
                    <DeleteIcon />
                  </IconButton>
                </TableCell>
              </TableRow>
            ))}
          </TableBody>
        </Table>
      </TableContainer>

      <Dialog open={open} onClose={() => setOpen(false)} maxWidth="sm" fullWidth>
        <DialogTitle>Add New PNR</DialogTitle>
        <DialogContent>
          {error && (
            <Alert severity="error" sx={{ mb: 2 }}>
              {error}
            </Alert>
          )}
          <TextField
            margin="dense"
            required
            fullWidth
            label="PNR Number"
            value={formData.pnr_number}
            onChange={(e) => setFormData({ ...formData, pnr_number: e.target.value.toUpperCase() })}
            sx={{ mb: 2 }}
          />
          <TextField
            margin="dense"
            required
            fullWidth
            label="Origin Airport (e.g., BLR)"
            value={formData.origin_airport}
            onChange={(e) => setFormData({ ...formData, origin_airport: e.target.value.toUpperCase() })}
            sx={{ mb: 2 }}
          />
          <TextField
            margin="dense"
            required
            fullWidth
            label="Destination Airport (e.g., LAX)"
            value={formData.destination_airport}
            onChange={(e) => setFormData({ ...formData, destination_airport: e.target.value.toUpperCase() })}
            sx={{ mb: 2 }}
          />
          <TextField
            margin="dense"
            required
            fullWidth
            type="date"
            label="Departure Date"
            value={formData.departure_date}
            onChange={(e) => setFormData({ ...formData, departure_date: e.target.value })}
            InputLabelProps={{ shrink: true }}
            sx={{ mb: 2 }}
          />
          <TextField
            margin="dense"
            fullWidth
            label="Flight Number (optional)"
            value={formData.flight_number}
            onChange={(e) => setFormData({ ...formData, flight_number: e.target.value })}
            sx={{ mb: 2 }}
          />
          <TextField
            margin="dense"
            fullWidth
            label="Airline Code (optional)"
            value={formData.airline_code}
            onChange={(e) => setFormData({ ...formData, airline_code: e.target.value.toUpperCase() })}
          />
        </DialogContent>
        <DialogActions>
          <Button onClick={() => setOpen(false)}>Cancel</Button>
          <Button onClick={handleSubmit} variant="contained">
            Add PNR
          </Button>
        </DialogActions>
      </Dialog>
    </Box>
  )
}

