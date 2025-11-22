import { useEffect, useState, useRef } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import {
  Typography,
  Paper,
  TextField,
  Button,
  Box,
  List,
  ListItem,
  ListItemText,
  IconButton,
  Avatar,
} from '@mui/material'
import SendIcon from '@mui/icons-material/Send'
import MicIcon from '@mui/icons-material/Mic'
import VolumeUpIcon from '@mui/icons-material/VolumeUp'
import ArrowBackIcon from '@mui/icons-material/ArrowBack'
import api from '../services/api'
import { useAuth } from '../contexts/AuthContext'
import { format } from 'date-fns'

interface Message {
  id: number
  sender_id: number
  receiver_id: number
  message_text: string | null
  translated_text: string | null
  message_type: string
  created_at: string
}

export default function Chat() {
  const { matchId } = useParams<{ matchId: string }>()
  const navigate = useNavigate()
  const { user } = useAuth()
  const [messages, setMessages] = useState<Message[]>([])
  const [newMessage, setNewMessage] = useState('')
  const [isRecording, setIsRecording] = useState(false)
  const messagesEndRef = useRef<HTMLDivElement>(null)

  useEffect(() => {
    if (matchId) {
      fetchMessages()
      // Poll for new messages every 5 seconds
      const interval = setInterval(fetchMessages, 5000)
      return () => clearInterval(interval)
    }
  }, [matchId])

  useEffect(() => {
    scrollToBottom()
  }, [messages])

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' })
  }

  const fetchMessages = async () => {
    try {
      const response = await api.get(`/messages/match/${matchId}`)
      setMessages(response.data)
    } catch (error) {
      console.error('Failed to fetch messages:', error)
    }
  }

  const handleSend = async () => {
    if (!newMessage.trim() || !matchId) return

    try {
      await api.post('/messages', {
        match_id: parseInt(matchId),
        message_text: newMessage,
        message_type: 'text',
      })
      setNewMessage('')
      fetchMessages()
    } catch (error) {
      console.error('Failed to send message:', error)
    }
  }

  const handleVoiceMessage = () => {
    // Voice message functionality would be implemented here
    // Using Web Speech API for recording
    if (!isRecording) {
      // Start recording
      setIsRecording(true)
      // Implementation would use MediaRecorder API
    } else {
      // Stop recording and send
      setIsRecording(false)
    }
  }

  const playTranslatedMessage = (text: string) => {
    // Text-to-speech functionality
    if ('speechSynthesis' in window) {
      const utterance = new SpeechSynthesisUtterance(text)
      utterance.lang = 'en-US' // Could be dynamic based on language
      window.speechSynthesis.speak(utterance)
    }
  }

  return (
    <Box>
      <Box display="flex" alignItems="center" mb={2}>
        <IconButton onClick={() => navigate('/matches')} sx={{ mr: 1 }}>
          <ArrowBackIcon />
        </IconButton>
        <Typography variant="h5">Chat</Typography>
      </Box>

      <Paper
        sx={{
          height: '60vh',
          display: 'flex',
          flexDirection: 'column',
          p: 2,
        }}
      >
        <List sx={{ flexGrow: 1, overflow: 'auto', mb: 2 }}>
          {messages.map((message) => {
            const isOwn = message.sender_id === user?.id
            return (
              <ListItem
                key={message.id}
                sx={{
                  justifyContent: isOwn ? 'flex-end' : 'flex-start',
                  flexDirection: isOwn ? 'row-reverse' : 'row',
                }}
              >
                <Avatar sx={{ mx: 1 }}>{isOwn ? 'You' : 'Them'}</Avatar>
                <Box
                  sx={{
                    bgcolor: isOwn ? 'primary.light' : 'grey.300',
                    borderRadius: 2,
                    p: 1,
                    maxWidth: '70%',
                  }}
                >
                  <ListItemText
                    primary={message.translated_text || message.message_text}
                    secondary={format(new Date(message.created_at), 'HH:mm')}
                  />
                  {message.translated_text && (
                    <IconButton
                      size="small"
                      onClick={() => playTranslatedMessage(message.translated_text!)}
                    >
                      <VolumeUpIcon fontSize="small" />
                    </IconButton>
                  )}
                </Box>
              </ListItem>
            )
          })}
          <div ref={messagesEndRef} />
        </List>

        <Box display="flex" gap={1}>
          <TextField
            fullWidth
            variant="outlined"
            placeholder="Type your message..."
            value={newMessage}
            onChange={(e) => setNewMessage(e.target.value)}
            onKeyPress={(e) => {
              if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault()
                handleSend()
              }
            }}
          />
          <IconButton
            color={isRecording ? 'error' : 'default'}
            onClick={handleVoiceMessage}
          >
            <MicIcon />
          </IconButton>
          <Button
            variant="contained"
            endIcon={<SendIcon />}
            onClick={handleSend}
            disabled={!newMessage.trim()}
          >
            Send
          </Button>
        </Box>
      </Paper>
    </Box>
  )
}

