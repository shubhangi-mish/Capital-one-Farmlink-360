import React, { useState, useRef, useEffect } from 'react';
import {
  Box,
  Paper,
  TextField,
  IconButton,
  Typography,
  Avatar,
  Chip,
  CircularProgress,
  Alert,
  Divider,
  Fade,
  Tooltip,
} from '@mui/material';
import {
  Send as SendIcon,
  SmartToy as AgentIcon,
  Person as UserIcon,
  Refresh as RefreshIcon,
  Clear as ClearIcon,
} from '@mui/icons-material';
import { useAuth } from '../contexts/AuthContext';
import { useChat } from '../contexts/ChatContext';

const ChatInterface = ({ isOpen, onClose }) => {
  const [inputValue, setInputValue] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState('');
  const [agentUsed, setAgentUsed] = useState('');
  const messagesEndRef = useRef(null);
  const { user } = useAuth();
  const { 
    chatHistory, 
    addMessage, 
    clearChat, 
    markAsRead,
    getChatStats 
  } = useChat();

  // Initialize welcome message if no chat history
  useEffect(() => {
    if (chatHistory.length === 0) {
      const welcomeMessage = {
        type: 'agent',
        content: `Hello ${user?.name || 'Farmer'}! 👋 I'm your AI agricultural assistant. I can help you with:\n\n🌾 **Irrigation & Water Management**\n🐛 **Pest Control & Disease Management**\n📊 **Market Analysis & Pricing**\n💰 **Credit & Financial Planning**\n\nJust ask me anything about farming!`,
        agent: 'Orchestrator',
        confidence: 0.95
      };
      addMessage(welcomeMessage);
    }
  }, [user, chatHistory.length, addMessage]);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [chatHistory]);

  // Mark messages as read when chat is opened
  useEffect(() => {
    if (isOpen) {
      markAsRead();
    }
  }, [isOpen, markAsRead]);

  const handleSendMessage = async () => {
    if (!inputValue.trim() || isLoading) return;

    const userMessage = {
      type: 'user',
      content: inputValue,
    };

    addMessage(userMessage);
    setInputValue('');
    setIsLoading(true);
    setError('');
    setAgentUsed('');

    try {
      // Call the backend agents API
      const response = await fetch('/api/agents/query', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          query: inputValue,
          agent_type: 'auto', // Let the system decide which agent to use
          context: {
            user_id: user?.id,
            user_role: user?.role,
            farm_size: user?.farmSize,
            location: user?.location
          }
        }),
      });

      if (!response.ok) {
        throw new Error('Failed to get response from AI agents');
      }

      const data = await response.json();
      
      if (data.success) {
        const agentMessage = {
          type: 'agent',
          content: data.response,
          agent: data.agent_used || 'AI Assistant',
          confidence: 0.9
        };

        addMessage(agentMessage);
        setAgentUsed(data.agent_used || 'AI Assistant');
      } else {
        throw new Error(data.error || 'Failed to get response');
      }
    } catch (err) {
      console.error('Chat error:', err);
      setError(err.message);
      
      // Add error message to chat
      const errorMessage = {
        type: 'error',
        content: `Sorry, I encountered an error: ${err.message}. Please try again or check your connection.`,
      };
      
      addMessage(errorMessage);
    } finally {
      setIsLoading(false);
    }
  };

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSendMessage();
    }
  };

  const handleClearChat = () => {
    clearChat();
    setError('');
    setAgentUsed('');
  };

  const getMessageStyle = (message) => {
    switch (message.type) {
      case 'user':
        return {
          alignSelf: 'flex-end',
          backgroundColor: 'primary.main',
          color: 'white',
          maxWidth: '70%',
        };
      case 'agent':
        return {
          alignSelf: 'flex-start',
          backgroundColor: 'background.paper',
          color: 'text.primary',
          maxWidth: '80%',
          border: '1px solid',
          borderColor: 'divider',
        };
      case 'error':
        return {
          alignSelf: 'center',
          backgroundColor: 'error.light',
          color: 'error.contrastText',
          maxWidth: '90%',
        };
      default:
        return {};
    }
  };

  const formatTimestamp = (timestamp) => {
    return new Date(timestamp).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
  };

  const chatStats = getChatStats();

  if (!isOpen) return null;

  return (
    <Fade in={isOpen}>
      <Paper
        elevation={8}
        sx={{
          position: 'fixed',
          bottom: 20,
          right: 20,
          width: 400,
          height: 600,
          display: 'flex',
          flexDirection: 'column',
          zIndex: 1000,
          overflow: 'hidden',
        }}
      >
        {/* Chat Header */}
        <Box
          sx={{
            backgroundColor: 'primary.main',
            color: 'white',
            p: 2,
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'space-between',
          }}
        >
          <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
            <AgentIcon />
            <Typography variant="h6">AI Farm Assistant</Typography>
          </Box>
          <Box sx={{ display: 'flex', gap: 1 }}>
            <Tooltip title="Clear Chat">
              <IconButton size="small" onClick={handleClearChat} sx={{ color: 'white' }}>
                <ClearIcon />
              </IconButton>
            </Tooltip>
            <Tooltip title="Close Chat">
              <IconButton size="small" onClick={onClose} sx={{ color: 'white' }}>
                ✕
              </IconButton>
            </Tooltip>
          </Box>
        </Box>

        {/* Chat Stats */}
        <Box sx={{ p: 1, backgroundColor: 'grey.50', borderBottom: 1, borderColor: 'divider' }}>
          <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
            <Typography variant="caption" color="text.secondary">
              {chatStats.totalMessages} messages • {chatStats.userMessages} queries
            </Typography>
            {agentUsed && (
              <Typography variant="caption" color="text.secondary">
                Using: <Chip size="small" label={agentUsed} color="primary" variant="outlined" />
              </Typography>
            )}
          </Box>
        </Box>

        {/* Error Display */}
        {error && (
          <Alert severity="error" sx={{ m: 1 }}>
            {error}
          </Alert>
        )}

        {/* Messages Area */}
        <Box
          sx={{
            flex: 1,
            overflowY: 'auto',
            p: 2,
            display: 'flex',
            flexDirection: 'column',
            gap: 2,
          }}
        >
          {chatHistory.map((message) => (
            <Box
              key={message.id}
              sx={{
                display: 'flex',
                gap: 1,
                ...getMessageStyle(message),
              }}
            >
              {/* Avatar */}
              <Avatar
                sx={{
                  width: 32,
                  height: 32,
                  bgcolor: message.type === 'user' ? 'primary.main' : 'secondary.main',
                }}
              >
                {message.type === 'user' ? <UserIcon /> : <AgentIcon />}
              </Avatar>

              {/* Message Content */}
              <Box
                sx={{
                  p: 2,
                  borderRadius: 2,
                  ...getMessageStyle(message),
                  wordBreak: 'break-word',
                }}
              >
                <Typography variant="body2" sx={{ whiteSpace: 'pre-line' }}>
                  {message.content}
                </Typography>
                
                {/* Message Footer */}
                <Box sx={{ display: 'flex', alignItems: 'center', gap: 1, mt: 1 }}>
                  <Typography variant="caption" color="text.secondary">
                    {formatTimestamp(message.timestamp)}
                  </Typography>
                  
                  {message.agent && message.type === 'agent' && (
                    <Chip
                      size="small"
                      label={message.agent}
                      variant="outlined"
                      sx={{ height: 20 }}
                    />
                  )}
                  
                  {message.confidence && (
                    <Typography variant="caption" color="text.secondary">
                      {Math.round(message.confidence * 100)}% confident
                    </Typography>
                  )}
                </Box>
              </Box>
            </Box>
          ))}

          {/* Loading Indicator */}
          {isLoading && (
            <Box sx={{ display: 'flex', alignItems: 'center', gap: 1, alignSelf: 'flex-start' }}>
              <Avatar sx={{ width: 32, height: 32, bgcolor: 'secondary.main' }}>
                <AgentIcon />
              </Avatar>
              <Box sx={{ p: 2, borderRadius: 2, backgroundColor: 'background.paper' }}>
                <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
                  <CircularProgress size={16} />
                  <Typography variant="body2">AI is thinking...</Typography>
                </Box>
              </Box>
            </Box>
          )}

          <div ref={messagesEndRef} />
        </Box>

        {/* Input Area */}
        <Box sx={{ p: 2, borderTop: 1, borderColor: 'divider' }}>
          <Box sx={{ display: 'flex', gap: 1 }}>
            <TextField
              fullWidth
              variant="outlined"
              placeholder="Ask me about farming, irrigation, pests, market prices, or loans..."
              value={inputValue}
              onChange={(e) => setInputValue(e.target.value)}
              onKeyPress={handleKeyPress}
              disabled={isLoading}
              size="small"
              multiline
              maxRows={3}
            />
            <IconButton
              onClick={handleSendMessage}
              disabled={!inputValue.trim() || isLoading}
              color="primary"
              sx={{ alignSelf: 'flex-end' }}
            >
              <SendIcon />
            </IconButton>
          </Box>
          
          <Typography variant="caption" color="text.secondary" sx={{ mt: 1, display: 'block' }}>
            Press Enter to send, Shift+Enter for new line
          </Typography>
        </Box>
      </Paper>
    </Fade>
  );
};

export default ChatInterface;
