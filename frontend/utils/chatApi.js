/**
 * API utility for chat functionality
 * Handles communication between frontend chat and backend API
 */

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

/**
 * Send a message to the chatbot API
 * @param {string} message - The user's message
 * @returns {Promise<Object>} Response from the chatbot API
 */
export const sendChatMessage = async (message) => {
  try {
    const response = await fetch(`${API_BASE_URL}/api/v1/chat/`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ message }),
    });

    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }

    const data = await response.json();
    return {
      success: true,
      response: data.response,
      data: data
    };
  } catch (error) {
    console.error('Error sending chat message:', error);
    return {
      success: false,
      error: error.message,
      response: 'Sorry, I encountered an error. Please try again.'
    };
  }
};

/**
 * Send voice data to be processed by the voice API
 * @param {Blob} audioBlob - The recorded audio data
 * @returns {Promise<Object>} Response from the voice API
 */
export const sendVoiceCommand = async (audioBlob) => {
  try {
    const formData = new FormData();
    formData.append('audio', audioBlob, 'recording.wav');

    const response = await fetch(`${API_BASE_URL}/api/v1/voice/`, {
      method: 'POST',
      body: formData,
    });

    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }

    const data = await response.json();
    return {
      success: true,
      transcription: data.transcription,
      data: data
    };
  } catch (error) {
    console.error('Error sending voice command:', error);
    return {
      success: false,
      error: error.message,
      transcription: null
    };
  }
};

/**
 * Get chat history (if implemented in backend)
 * @returns {Promise<Object>} Chat history
 */
export const getChatHistory = async () => {
  try {
    const response = await fetch(`${API_BASE_URL}/api/v1/chat/history`, {
      method: 'GET',
      headers: {
        'Content-Type': 'application/json',
      },
    });

    if (!response.ok) {
      // If history endpoint doesn't exist, return empty array
      if (response.status === 404 || response.status === 405) {
        return {
          success: true,
          history: [],
        };
      }
      throw new Error(`HTTP error! status: ${response.status}`);
    }

    const data = await response.json();
    return {
      success: true,
      history: data.history || [],
    };
  } catch (error) {
    console.error('Error getting chat history:', error);
    return {
      success: false,
      error: error.message,
      history: [],
    };
  }
};

/**
 * Clear chat history (if implemented in backend)
 * @returns {Promise<Object>} Result of clearing history
 */
export const clearChatHistory = async () => {
  try {
    const response = await fetch(`${API_BASE_URL}/api/v1/chat/clear`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
    });

    if (!response.ok) {
      // If clear endpoint doesn't exist, treat as success
      if (response.status === 404 || response.status === 405) {
        return {
          success: true,
          message: 'Chat history cleared locally',
        };
      }
      throw new Error(`HTTP error! status: ${response.status}`);
    }

    const data = await response.json();
    return {
      success: true,
      data,
    };
  } catch (error) {
    console.error('Error clearing chat history:', error);
    return {
      success: false,
      error: error.message,
    };
  }
};

/**
 * Health check for the chat API
 * @returns {Promise<boolean>} Whether the API is accessible
 */
export const checkChatApiHealth = async () => {
  try {
    const response = await fetch(`${API_BASE_URL}/health`, {
      method: 'GET',
    });

    return response.ok;
  } catch (error) {
    console.error('Error checking API health:', error);
    return false;
  }
};