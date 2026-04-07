// frontend/src/lib/api.ts
const API_BASE_URL = 'http://127.0.0.1:8000/api/chat';

export const api = {
  sendMessage: async (message: string, sessionId?: number) => {
    const response = await fetch(`${API_BASE_URL}/send/`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        message,
        session_id: sessionId,
      }),
    });

    if (!response.ok) {
      const error = await response.json().catch(() => ({}));
      throw new Error(error.error || 'Failed to send message');
    }

    return response.json();
  },

  getChatHistory: async (sessionId: number) => {
    const response = await fetch(`${API_BASE_URL}/history/${sessionId}/`);
    if (!response.ok) throw new Error('Failed to fetch history');
    return response.json();
  },

  getAllSessions: async () => {
    const response = await fetch(`${API_BASE_URL}/sessions/`);
    if (!response.ok) throw new Error('Failed to fetch sessions');
    return response.json();
  },
};