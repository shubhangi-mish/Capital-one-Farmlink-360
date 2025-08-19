import React from 'react';
import {
  Fab,
  Badge,
  Tooltip,
  Zoom,
  Box,
} from '@mui/material';
import {
  Chat as ChatIcon,
  Close as CloseIcon,
} from '@mui/icons-material';
import ChatInterface from './ChatInterface';
import { useChat } from '../contexts/ChatContext';

const ChatButton = () => {
  const { 
    isChatOpen, 
    openChat, 
    closeChat, 
    unreadCount 
  } = useChat();

  const handleChatToggle = () => {
    if (isChatOpen) {
      closeChat();
    } else {
      openChat();
    }
  };

  return (
    <>
      {/* Floating Chat Button */}
      <Box
        sx={{
          position: 'fixed',
          bottom: 20,
          right: 20,
          zIndex: 999,
        }}
      >
        <Tooltip
          title={isChatOpen ? "Close Chat" : "Chat with AI Assistant"}
          placement="left"
          TransitionComponent={Zoom}
        >
          <Fab
            color="primary"
            onClick={handleChatToggle}
            sx={{
              width: 60,
              height: 60,
              boxShadow: 3,
              '&:hover': {
                transform: 'scale(1.1)',
                boxShadow: 6,
              },
              transition: 'all 0.2s ease-in-out',
            }}
          >
            <Badge badgeContent={unreadCount} color="error">
              {isChatOpen ? <CloseIcon /> : <ChatIcon />}
            </Badge>
          </Fab>
        </Tooltip>
      </Box>

      {/* Chat Interface */}
      <ChatInterface
        isOpen={isChatOpen}
        onClose={closeChat}
      />
    </>
  );
};

export default ChatButton;
