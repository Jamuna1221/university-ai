import { useState, useRef, useEffect } from 'react';
import './App.css';

function App() {
  const [query, setQuery] = useState('');
  const [messages, setMessages] = useState([
    { type: 'bot', text: 'Hello! I\'m your University AI Assistant. Ask me about rules, courses, events, departments, or student feedback!' }
  ]);
  const [loading, setLoading] = useState(false);
  const messagesEndRef = useRef(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!query.trim()) return;

    const userMessage = { type: 'user', text: query };
    setMessages(prev => [...prev, userMessage]);
    setLoading(true);
    setQuery('');

    try {
      const response = await fetch('http://localhost:5000/query', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ query })
      });
      
      if (!response.ok) {
        throw new Error('Backend not responding');
      }
      
      const data = await response.json();
      const botMessage = { type: 'bot', text: data.answer || 'No answer received' };
      setMessages(prev => [...prev, botMessage]);
    } catch (error) {
      const errorMessage = { 
        type: 'bot', 
        text: '⚠️ Cannot connect to backend. Make sure Flask server is running on port 5000.' 
      };
      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setLoading(false);
    }
  };

  const quickQuestions = [
    "What are the hostel rules?",
    "Tell me about Computer Science courses",
    "What events are upcoming?",
    "Summarize student feedback"
  ];

  const handleQuickQuestion = (question) => {
    setQuery(question);
  };

  return (
    <div className="app-container">
      <div className="chat-wrapper">
        <div className="chat-header">
          <div className="header-content">
            <div className="logo">🎓</div>
            <div className="header-text">
              <h1>University AI Assistant</h1>
              <p>Powered by RAG & DeepSeek AI</p>
            </div>
          </div>
        </div>

        <div className="messages-area">
          {messages.map((msg, idx) => (
            <div key={idx} className={`message-wrapper ${msg.type}`}>
              <div className="message-bubble">
                <div className="message-icon">
                  {msg.type === 'user' ? '👤' : '🤖'}
                </div>
                <div className="message-text">{msg.text}</div>
              </div>
            </div>
          ))}
          {loading && (
            <div className="message-wrapper bot">
              <div className="message-bubble">
                <div className="message-icon">🤖</div>
                <div className="typing-indicator">
                  <span></span>
                  <span></span>
                  <span></span>
                </div>
              </div>
            </div>
          )}
          <div ref={messagesEndRef} />
        </div>

        {messages.length === 1 && (
          <div className="quick-questions">
            <p className="quick-title">Try asking:</p>
            <div className="quick-buttons">
              {quickQuestions.map((q, idx) => (
                <button 
                  key={idx} 
                  className="quick-btn"
                  onClick={() => handleQuickQuestion(q)}
                >
                  {q}
                </button>
              ))}
            </div>
          </div>
        )}

        <form onSubmit={handleSubmit} className="input-area">
          <input
            type="text"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Ask me anything about the university..."
            disabled={loading}
            className="chat-input"
          />
          <button type="submit" disabled={loading || !query.trim()} className="send-btn">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
              <path d="M22 2L11 13M22 2l-7 20-4-9-9-4 20-7z"/>
            </svg>
          </button>
        </form>
      </div>
    </div>
  );
}

export default App;

