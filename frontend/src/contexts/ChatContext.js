import React, { createContext, useContext, useState, useEffect } from 'react';

const ChatContext = createContext();

export const useChat = () => {
  const context = useContext(ChatContext);
  if (!context) {
    throw new Error('useChat must be used within a ChatProvider');
  }
  return context;
};

export const ChatProvider = ({ children }) => {
  const [chatHistory, setChatHistory] = useState([]);
  const [unreadCount, setUnreadCount] = useState(0);
  const [isChatOpen, setIsChatOpen] = useState(false);

  // Load chat history from localStorage on mount
  useEffect(() => {
    const savedHistory = localStorage.getItem('farmlink_chat_history');
    if (savedHistory) {
      try {
        const parsed = JSON.parse(savedHistory);
        setChatHistory(parsed);
      } catch (error) {
        console.error('Failed to parse chat history:', error);
      }
    }
  }, []);

  // Save chat history to localStorage whenever it changes
  useEffect(() => {
    localStorage.setItem('farmlink_chat_history', JSON.stringify(chatHistory));
  }, [chatHistory]);

  // Add a new message to chat history
  const addMessage = (message) => {
    const newMessage = {
      ...message,
      id: Date.now(),
      timestamp: new Date()
    };
    
    setChatHistory(prev => [...prev, newMessage]);
    
    // Increment unread count if chat is closed
    if (!isChatOpen) {
      setUnreadCount(prev => prev + 1);
    }
  };

  // Clear chat history
  const clearChat = () => {
    setChatHistory([]);
    setUnreadCount(0);
    localStorage.removeItem('farmlink_chat_history');
  };

  // Mark messages as read
  const markAsRead = () => {
    setUnreadCount(0);
  };

  // Open chat
  const openChat = () => {
    setIsChatOpen(true);
    markAsRead();
  };

  // Close chat
  const closeChat = () => {
    setIsChatOpen(false);
  };

  // Get chat statistics
  const getChatStats = () => {
    const totalMessages = chatHistory.length;
    const userMessages = chatHistory.filter(m => m.type === 'user').length;
    const agentMessages = chatHistory.filter(m => m.type === 'agent').length;
    const errorMessages = chatHistory.filter(m => m.type === 'error').length;
    
    return {
      totalMessages,
      userMessages,
      agentMessages,
      errorMessages,
      unreadCount
    };
  };

  // Get recent messages for quick access
  const getRecentMessages = (count = 5) => {
    return chatHistory.slice(-count);
  };

  // Search messages by content
  const searchMessages = (query) => {
    if (!query.trim()) return [];
    
    const searchTerm = query.toLowerCase();
    return chatHistory.filter(message => 
      message.content.toLowerCase().includes(searchTerm) ||
      (message.agent && message.agent.toLowerCase().includes(searchTerm))
    );
  };

  const value = {
    chatHistory,
    unreadCount,
    isChatOpen,
    addMessage,
    clearChat,
    markAsRead,
    openChat,
    closeChat,
    getChatStats,
    getRecentMessages,
    searchMessages
  };

  return (
    <ChatContext.Provider value={value}>
      {children}
    </ChatContext.Provider>
  );
};

