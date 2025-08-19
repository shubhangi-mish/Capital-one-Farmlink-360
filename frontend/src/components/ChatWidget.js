import React from 'react';
import {
  Card,
  CardContent,
  CardHeader,
  Typography,
  Box,
  Button,
  Avatar,
  Chip,
  Divider,
  List,
  ListItem,
  ListItemAvatar,
  ListItemText,
  IconButton,
} from '@mui/material';
import {
  Chat as ChatIcon,
  SmartToy as AgentIcon,
  Person as UserIcon,
  OpenInNew as OpenIcon,
} from '@mui/icons-material';
import { useChat } from '../contexts/ChatContext';
import { useAuth } from '../contexts/AuthContext';

const ChatWidget = ({ maxMessages = 3, showHeader = true }) => {
  const { 
    chatHistory, 
    openChat, 
    getChatStats,
    getRecentMessages 
  } = useChat();
  const { user } = useAuth();

  const recentMessages = getRecentMessages(maxMessages);
  const chatStats = getChatStats();

  const getMessageIcon = (messageType) => {
    switch (messageType) {
      case 'user':
        return <UserIcon />;
      case 'agent':
        return <AgentIcon />;
      default:
        return <ChatIcon />;
    }
  };

  const getMessageColor = (messageType) => {
    switch (messageType) {
      case 'user':
        return 'primary.main';
      case 'agent':
        return 'secondary.main';
      default:
        return 'grey.500';
    }
  };

  const formatMessagePreview = (content) => {
    const maxLength = 60;
    if (content.length <= maxLength) return content;
    return content.substring(0, maxLength) + '...';
  };

  const formatTimestamp = (timestamp) => {
    const now = new Date();
    const messageTime = new Date(timestamp);
    const diffInHours = (now - messageTime) / (1000 * 60 * 60);
    
    if (diffInHours < 1) {
      return 'Just now';
    } else if (diffInHours < 24) {
      return `${Math.floor(diffInHours)}h ago`;
    } else {
      return messageTime.toLocaleDateString();
    }
  };

  if (chatHistory.length === 0) {
    return (
      <Card elevation={2}>
        <CardContent sx={{ textAlign: 'center', py: 3 }}>
          <ChatIcon sx={{ fontSize: 48, color: 'text.secondary', mb: 2 }} />
          <Typography variant="h6" color="text.secondary" gutterBottom>
            Start a Conversation
          </Typography>
          <Typography variant="body2" color="text.secondary" sx={{ mb: 2 }}>
            Ask your AI assistant about farming, irrigation, pests, market prices, or loans
          </Typography>
          <Button
            variant="contained"
            startIcon={<ChatIcon />}
            onClick={openChat}
            size="small"
          >
            Open Chat
          </Button>
        </CardContent>
      </Card>
    );
  }

  return (
    <Card elevation={2}>
      {showHeader && (
        <CardHeader
          title={
            <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
              <ChatIcon color="primary" />
              <Typography variant="h6">Recent Chat Activity</Typography>
            </Box>
          }
          action={
            <Button
              size="small"
              variant="outlined"
              startIcon={<OpenIcon />}
              onClick={openChat}
            >
              Open Full Chat
            </Button>
          }
          subheader={
            <Box sx={{ display: 'flex', gap: 2, mt: 1 }}>
              <Chip 
                size="small" 
                label={`${chatStats.totalMessages} total`} 
                variant="outlined" 
              />
              <Chip 
                size="small" 
                label={`${chatStats.userMessages} queries`} 
                variant="outlined" 
              />
              {chatStats.unreadCount > 0 && (
                <Chip 
                  size="small" 
                  label={`${chatStats.unreadCount} unread`} 
                  color="error" 
                  variant="outlined" 
                />
              )}
            </Box>
          }
        />
      )}

      <CardContent sx={{ pt: 0 }}>
        <List sx={{ py: 0 }}>
          {recentMessages.map((message, index) => (
            <React.Fragment key={message.id}>
              <ListItem
                sx={{
                  px: 0,
                  py: 1,
                  '&:hover': {
                    backgroundColor: 'action.hover',
                    borderRadius: 1,
                  },
                }}
              >
                <ListItemAvatar sx={{ minWidth: 40 }}>
                  <Avatar
                    sx={{
                      width: 32,
                      height: 32,
                      bgcolor: getMessageColor(message.type),
                    }}
                  >
                    {getMessageIcon(message.type)}
                  </Avatar>
                </ListItemAvatar>
                
                <ListItemText
                  primary={
                    <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
                      <Typography variant="body2" sx={{ fontWeight: 500 }}>
                        {message.type === 'user' ? 'You' : message.agent || 'AI Assistant'}
                      </Typography>
                      {message.agent && message.type === 'agent' && (
                        <Chip
                          size="small"
                          label={message.agent}
                          variant="outlined"
                          sx={{ height: 20, fontSize: '0.7rem' }}
                        />
                      )}
                    </Box>
                  }
                  secondary={
                    <Box>
                      <Typography variant="body2" color="text.primary" sx={{ mb: 0.5 }}>
                        {formatMessagePreview(message.content)}
                      </Typography>
                      <Typography variant="caption" color="text.secondary">
                        {formatTimestamp(message.timestamp)}
                      </Typography>
                    </Box>
                  }
                />
              </ListItem>
              
              {index < recentMessages.length - 1 && (
                <Divider variant="inset" component="li" />
              )}
            </React.Fragment>
          ))}
        </List>

        {chatHistory.length > maxMessages && (
          <Box sx={{ mt: 2, textAlign: 'center' }}>
            <Button
              size="small"
              variant="text"
              onClick={openChat}
              startIcon={<ChatIcon />}
            >
              View All Messages ({chatHistory.length})
            </Button>
          </Box>
        )}
      </CardContent>
    </Card>
  );
};

export default ChatWidget;

