# Phase III: AI-Powered Todo Chatbot

## Overview
Phase III extends the existing Phase II Full-Stack Todo Application by adding an AI-powered conversational interface. The chatbot allows users to manage their todos using natural language commands instead of manual UI interactions.


![ai-chatbot](to-do-app-chatbot.PNG)

## Architecture

### Components
1. **Frontend Chat UI** (Next.js)
   - Chat interface at `/chat`
   - Real-time messaging with AI assistant
   - Integration with existing todo list UI

2. **Backend Chat Controller** (FastAPI)
   - Chat API endpoint at `POST /api/v1/chat`
   - Processes user messages using AI agent

3. **AI Agent** (OpenAI Assistant SDK)
   - Uses GPT-4 Turbo model with function calling
   - Interprets natural language commands
   - Maps user intent to todo operations

4. **MCP Tools for Todo Operations**
   - `create_todo`: Create new todos
   - `update_todo`: Update existing todos
   - `delete_todo`: Delete todos
   - `complete_todo`: Mark todos as complete/incomplete
   - `list_todos`: List todos with filters

5. **Existing Todo REST APIs** (from Phase II)
   - Maintains all existing functionality
   - Backward compatibility preserved

6. **SQLModel Database** (from Phase II)
   - Shared database with existing todo functionality

## Features

### Natural Language Commands
The AI chatbot supports various natural language commands:

- **Creating todos**: "Add buy groceries", "Create a task to call mom tomorrow"
- **Updating todos**: "Change the title of my first task to 'updated task'"
- **Deleting todos**: "Delete the todo with ID 3", "Remove my shopping task"
- **Marking complete**: "Mark my shopping task as completed", "Complete task 5"
- **Listing todos**: "Show all my todos", "Show high priority tasks"

### UI Integration
- Chat interface accessible from the main todo page
- Todos updated via chat reflect immediately in the todo list
- Maintains all existing Phase II functionality

## Setup and Installation

### Prerequisites
- Python 3.8+
- Node.js 16+
- OpenAI API key

### Backend Setup
1. Navigate to the Phase III backend directory:
   ```bash
   cd Phase III/AI Chatbot/backend
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up environment variables in `.env`:
   ```
   DATABASE_URL=sqlite:///./todo_app.db
   TODO_API_BASE_URL=http://localhost:8000
   OPENAI_API_KEY=your_openai_api_key_here
   ```

5. Start the backend server:
   ```bash
   uvicorn app.main:app --reload --port 8000
   ```

### Frontend Setup
1. Navigate to the Phase III frontend directory:
   ```bash
   cd Phase III/AI Chatbot/frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Set up environment variables in `.env.local`:
   ```
   NEXT_PUBLIC_API_URL=http://localhost:8000
   ```

4. Start the frontend development server:
   ```bash
   npm run dev
   ```

## API Endpoints

### Chat Endpoint
- **URL**: `POST /api/v1/chat/`
- **Request Body**:
  ```json
  {
    "message": "Your message to the AI assistant"
  }
  ```
- **Response**:
  ```json
  {
    "response": "AI's response to your message",
    "success": true
  }
  ```

### Existing Todo Endpoints (from Phase II)
All Phase II endpoints remain available and functional:
- `GET /api/v1/todos/` - List todos
- `POST /api/v1/todos/` - Create todo
- `GET /api/v1/todos/{id}` - Get specific todo
- `PUT /api/v1/todos/{id}` - Update todo
- `DELETE /api/v1/todos/{id}` - Delete todo
- `PATCH /api/v1/todos/{id}/complete` - Toggle completion

## Implementation Details

### AI Agent Architecture
The AI agent uses OpenAI's Assistant API with custom tools that map directly to the existing Todo API operations. When a user sends a message:

1. The message is processed by the GPT-4 Turbo model
2. The model determines which tool to call based on user intent
3. The appropriate tool function is executed, which calls the existing Todo API
4. The tool returns the result back to the AI model
5. The AI model generates a natural language response for the user

### Tool Functions
Each tool function in `todo_tools.py` makes HTTP requests to the existing Phase II Todo API endpoints, ensuring that all business logic and data persistence remains consistent.

## Testing

### Manual Testing
1. Start both backend and frontend servers
2. Navigate to `http://localhost:3000` in your browser
3. Test the chat functionality at `http://localhost:3000/chat`
4. Verify that todos created/updated via chat appear in the main todo list
5. Verify that all Phase II functionality remains intact

### Example Commands to Test
- "Add a new todo to buy milk"
- "Show all my todos"
- "Mark the first todo as complete"
- "Delete the todo with ID 2"
- "Update the title of todo 1 to 'updated task'"

## Security
- API keys are loaded via environment variables
- No secrets are exposed to the frontend
- All existing security measures from Phase II are preserved

## Deployment
For production deployment:
1. Use a proper PostgreSQL database instead of SQLite
2. Set secure environment variables
3. Configure proper CORS settings
4. Use a reverse proxy (nginx) in front of the backend
5. Deploy the frontend to a static hosting service

## Conclusion
Phase III successfully adds AI-powered conversational capabilities to the existing Todo application while maintaining full compatibility with Phase II functionality. The implementation follows Spec-Driven Development principles and reuses existing backend APIs as required.# evolution-of-todo-phase-III
