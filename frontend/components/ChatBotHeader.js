import React from 'react';

const ChatBotHeader = () => {
  return (
    <header className="chat-header">
      <div className="header-content">
        <h1>AI Todo Chatbot</h1>
        <p>Manage your todos with natural language</p>
      </div>
      <div className="header-icons">
        <button className="header-icon-btn">
          <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
            <circle cx="12" cy="12" r="10"></circle>
            <line x1="12" y1="8" x2="12" y2="12"></line>
            <line x1="12" y1="16" x2="12.01" y2="16"></line>
          </svg>
        </button>
      </div>

      <style jsx>{`
        .chat-header {
          display: flex;
          justify-content: space-between;
          align-items: center;
          padding: 15px 20px;
          background-color: #2c3e50;
          color: white;
          border-radius: 10px 10px 0 0;
        }

        .header-content h1 {
          margin: 0;
          font-size: 1.5rem;
        }

        .header-content p {
          margin: 5px 0 0 0;
          font-size: 0.9rem;
          opacity: 0.8;
        }

        .header-icons {
          display: flex;
          gap: 15px;
        }

        .header-icon-btn {
          background: none;
          border: none;
          color: white;
          cursor: pointer;
          padding: 5px;
          border-radius: 50%;
          display: flex;
          align-items: center;
          justify-content: center;
        }

        .header-icon-btn:hover {
          background-color: rgba(255, 255, 255, 0.1);
        }
      `}</style>
    </header>
  );
};

export default ChatBotHeader;