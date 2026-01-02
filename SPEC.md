# Phase III Specification
## AI-Powered Todo Chatbot

### 1. Overview
This specification defines the implementation of an AI-powered chatbot that allows
users to interact with the Todo application via natural language.

The chatbot will act as an intelligent interface over the existing Phase II Todo APIs.

---

### 2. System Architecture

#### Components
1. Frontend Chat UI (Next.js)
2. Backend Chat Controller (FastAPI)
3. AI Agent (OpenAI Agents SDK)
4. MCP Tools for Todo Operations
5. Existing Todo REST APIs
6. SQLModel Database

---

### 3. Backend Requirements

#### 3.1 Chat Endpoint
- Endpoint: `POST /api/v1/chat`
- Accepts user messages as text
- Returns AI-generated responses

#### 3.2 AI Agent
- Implement a TodoAgent using OpenAI Agents SDK
- The agent must:
  - Understand user intent
  - Decide which tool to call
  - Generate a human-readable response

#### 3.3 Tools (MCP)
Define the following tools:

- `create_todo`
- `update_todo`
- `delete_todo`
- `complete_todo`
- `list_todos`

Each tool must internally call the existing Todo REST APIs.

---

### 4. Intent Mapping Examples

| User Input | Tool Action |
|----------|------------|
| "Add buy milk" | create_todo |
| "Mark shopping complete" | complete_todo |
| "Delete task 4" | delete_todo |
| "Show my todos" | list_todos |

---

### 5. Frontend Requirements

#### Chat UI
- A chat page under `/chat`
- Input box for messages
- Message history display
- Loading indicator during AI response

#### Integration
- Chat UI must communicate with backend chat endpoint
- Todos updated via chat must reflect in the Todo list UI

---

### 6. Error Handling
- Invalid intents must return a friendly clarification message
- Backend errors must not crash the chatbot
- Agent must gracefully recover from failures

---

### 7. Security
- API keys must be loaded via environment variables
- No secrets must be exposed to frontend

---

### 8. Testing Criteria
- Chatbot can create a todo
- Chatbot can update a todo
- Chatbot can delete a todo
- Chatbot can mark todo complete
- Chatbot can list todos

---

### 9. Completion Definition
Phase III is complete when:
- Chatbot performs all core todo operations
- No Phase II functionality is broken
- All code is generated via Claude Code
