import React, { useState, useRef, useEffect } from 'react';

const ChatInput = ({ inputValue, setInputValue, handleSubmit, isLoading, onVoiceCommand }) => {
  const inputRef = React.useRef(null);
  const [isListening, setIsListening] = useState(false);
  const [recognition, setRecognition] = useState(null);

  const handleKeyDown = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSubmit(e);
    }
  };

  React.useEffect(() => {
    if (inputRef.current) {
      inputRef.current.focus();
    }
  }, []);

  // Initialize speech recognition
  useEffect(() => {
    if (typeof window !== 'undefined') {
      const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
      if (SpeechRecognition) {
        const recognitionInstance = new SpeechRecognition();
        recognitionInstance.continuous = false;
        recognitionInstance.interimResults = false;
        recognitionInstance.lang = 'en-US'; // Default to English, could be changed for Urdu

        recognitionInstance.onresult = (event) => {
          const transcript = event.results[0][0].transcript;
          setInputValue(transcript);
          setIsListening(false);
        };

        recognitionInstance.onerror = (event) => {
          console.error('Speech recognition error', event.error);
          setIsListening(false);
        };

        recognitionInstance.onend = () => {
          setIsListening(false);
        };

        setRecognition(recognitionInstance);
      }
    }
  }, []);

  const startListening = () => {
    if (recognition) {
      recognition.start();
      setIsListening(true);
    } else {
      alert('Speech recognition is not supported in your browser.');
    }
  };

  const stopListening = () => {
    if (recognition) {
      recognition.stop();
      setIsListening(false);
    }
  };

  const toggleListening = () => {
    if (isListening) {
      stopListening();
    } else {
      startListening();
    }
  };

  return (
    <form onSubmit={handleSubmit} className="chat-input-form">
      <input
        ref={inputRef}
        type="text"
        value={inputValue}
        onChange={(e) => setInputValue(e.target.value)}
        onKeyDown={handleKeyDown}
        placeholder="Type or speak your todo command..."
        disabled={isLoading}
        className="chat-input"
      />
      <button 
        type="button" 
        onClick={toggleListening}
        className={`voice-button ${isListening ? 'listening' : ''}`}
        disabled={isLoading}
        aria-label={isListening ? "Stop listening" : "Start listening"}
      >
        {isListening ? (
          <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
            <rect x="4" y="4" width="16" height="16" rx="2" ry="2"></rect>
            <line x1="9" y1="9" x2="15" y2="15"></line>
            <line x1="15" y1="9" x2="9" y2="15"></line>
          </svg>
        ) : (
          <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
            <path d="M12 1a3 3 0 0 0-3 3v8a3 3 0 0 0 6 0V4a3 3 0 0 0-3-3z"></path>
            <path d="M19 10v2a7 7 0 0 1-14 0v-2"></path>
            <line x1="12" y1="19" x2="12" y2="23"></line>
            <line x1="8" y1="23" x2="16" y2="23"></line>
          </svg>
        )}
      </button>
      <button type="submit" disabled={isLoading} className="send-button">
        Send
      </button>

      <style jsx>{`
        .chat-input-form {
          display: flex;
          gap: 10px;
          padding: 10px;
          background-color: white;
          border-radius: 24px;
          box-shadow: 0 -2px 10px rgba(0,0,0,0.1);
        }

        .chat-input {
          flex: 1;
          padding: 12px 16px;
          border: 1px solid #ddd;
          border-radius: 24px;
          font-size: 16px;
          outline: none;
          resize: none;
          min-height: 46px;
          max-height: 100px;
          overflow-y: auto;
        }

        .chat-input:focus {
          border-color: #3498db;
        }

        .voice-button {
          padding: 12px;
          background-color: #e74c3c;
          color: white;
          border: none;
          border-radius: 50%;
          cursor: pointer;
          display: flex;
          align-items: center;
          justify-content: center;
        }

        .voice-button:hover:not(:disabled) {
          background-color: #c0392b;
        }

        .voice-button:disabled {
          background-color: #bdc3c7;
          cursor: not-allowed;
        }

        .voice-button.listening {
          background-color: #2ecc71;
          animation: pulse 1.5s infinite;
        }

        .send-button {
          padding: 12px 24px;
          background-color: #3498db;
          color: white;
          border: none;
          border-radius: 24px;
          cursor: pointer;
          font-size: 16px;
          white-space: nowrap;
        }

        .send-button:hover:not(:disabled) {
          background-color: #2980b9;
        }

        .send-button:disabled {
          background-color: #bdc3c7;
          cursor: not-allowed;
        }

        @keyframes pulse {
          0% { box-shadow: 0 0 0 0 rgba(46, 204, 113, 0.7); }
          70% { box-shadow: 0 0 0 10px rgba(46, 204, 113, 0); }
          100% { box-shadow: 0 0 0 0 rgba(46, 204, 113, 0); }
        }
      `}</style>
    </form>
  );
};

export default ChatInput;