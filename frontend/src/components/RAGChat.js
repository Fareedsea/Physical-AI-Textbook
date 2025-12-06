import React, { useState, useEffect } from 'react';
import { ragAPI, analyticsAPI } from '../services/api';
import '../css/custom.css';

const RAGChat = () => {
  const [isOpen, setIsOpen] = useState(false);
  const [messages, setMessages] = useState([]);
  const [inputValue, setInputValue] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [sessionId, setSessionId] = useState('');

  // Initialize session ID
  useEffect(() => {
    const id = localStorage.getItem('rag_session_id') || `session_${Date.now()}`;
    localStorage.setItem('rag_session_id', id);
    setSessionId(id);
  }, []);

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!inputValue.trim() || isLoading) return;

    const userMessage = { id: Date.now(), text: inputValue, sender: 'user', timestamp: new Date() };
    setMessages(prev => [...prev, userMessage]);
    setInputValue('');
    setIsLoading(true);

    const startTime = Date.now();

    try {
      const response = await ragAPI.submitQuery(inputValue);

      const duration = (Date.now() - startTime) / 1000; // in seconds

      // Log the interaction
      try {
        await analyticsAPI.logInteraction({
          query_id: response.data.id,
          response_id: response.data.id, // In this case, they're the same
          duration: duration,
          session_id: sessionId
        });
      } catch (logError) {
        console.error('Error logging interaction:', logError);
      }

      const aiMessage = {
        id: Date.now() + 1,
        text: response.data.response,
        sender: 'ai',
        sources: response.data.sources,
        confidence: response.data.confidence,
        timestamp: new Date()
      };

      setMessages(prev => [...prev, aiMessage]);
    } catch (error) {
      const errorMessage = {
        id: Date.now() + 1,
        text: 'Sorry, I encountered an error processing your request. Please try again.',
        sender: 'ai',
        timestamp: new Date()
      };
      setMessages(prev => [...prev, errorMessage]);
      console.error('Error submitting query:', error);
    } finally {
      setIsLoading(false);
    }
  };

  const toggleChat = () => {
    setIsOpen(!isOpen);
  };

  return (
    <div className="rag-chat-container">
      {isOpen && (
        <div className="rag-chat-modal">
          <div className="rag-chat-header">
            <h3>Textbook AI Assistant</h3>
          </div>
          <div className="rag-chat-body">
            {messages.length === 0 ? (
              <div className="welcome-message">
                <p>Ask me anything about the Physical AI & Humanoid Robotics textbook!</p>
                <p>I can answer questions based on the textbook content.</p>
              </div>
            ) : (
              <div className="messages-container">
                {messages.map((message) => (
                  <div key={message.id} className={`message ${message.sender}`}>
                    <div className="message-content">
                      <p>{message.text}</p>
                      {message.sources && message.sources.length > 0 && (
                        <small className="sources">
                          Sources: {message.sources.slice(0, 3).join(', ')}
                          {message.sources.length > 3 && ` +${message.sources.length - 3} more`}
                        </small>
                      )}
                      {message.confidence !== undefined && (
                        <small className="confidence">
                          Confidence: {(message.confidence * 100).toFixed(1)}%
                        </small>
                      )}
                    </div>
                  </div>
                ))}
                {isLoading && (
                  <div className="message ai">
                    <div className="message-content">
                      <p>Thinking...</p>
                    </div>
                  </div>
                )}
              </div>
            )}
          </div>
          <div className="rag-chat-input">
            <form onSubmit={handleSubmit}>
              <textarea
                value={inputValue}
                onChange={(e) => setInputValue(e.target.value)}
                placeholder="Ask a question about the textbook..."
                disabled={isLoading}
              />
              <button
                type="submit"
                className="rag-chat-send-button"
                disabled={isLoading || !inputValue.trim()}
              >
                {isLoading ? 'Sending...' : 'Send'}
              </button>
            </form>
          </div>
        </div>
      )}
      <button className="rag-chat-button" onClick={toggleChat}>
        {isOpen ? '×' : '?'}
      </button>
    </div>
  );
};

export default RAGChat;