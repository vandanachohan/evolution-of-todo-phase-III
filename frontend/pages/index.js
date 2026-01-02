import { useState, useEffect, useRef } from 'react';
import Link from 'next/link';
import Head from 'next/head';

export default function Home() {
  const [todos, setTodos] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  const [filters, setFilters] = useState({
    completed: null,
    priority: null,
    search: '',
    sort: 'id',
    order: 'asc',
  });

  const [showAddForm, setShowAddForm] = useState(false);
  const [newTodo, setNewTodo] = useState({
    title: '',
    priority: 'medium',
    tags: '',
  });

  const [editingTodoId, setEditingTodoId] = useState(null);
  const [editingTodo, setEditingTodo] = useState({
    title: '',
    priority: 'medium',
    tags: '',
  });

  const inputRef = useRef(null);

  // ---------------------------
  // FETCH TODOS
  // ---------------------------
  const fetchTodos = async () => {
    setLoading(true);
    try {
      const query = new URLSearchParams();
      if (filters.completed !== null) query.append('completed', filters.completed ? 'true' : 'false');
      if (filters.priority) query.append('priority', filters.priority);
      if (filters.search) query.append('search', filters.search);
      if (filters.sort) query.append('sort', filters.sort);
      if (filters.order) query.append('order', filters.order);

      const res = await fetch(`${process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'}/api/v1/todos/?${query.toString()}`);
      if (!res.ok) throw new Error('Failed to fetch todos');

      const data = await res.json();
      setTodos(data);
      setError(null);
    } catch (err) {
      setError(err.message);
    }
    setLoading(false);
  };

  useEffect(() => {
    fetchTodos();
  }, [filters]);

  useEffect(() => {
    if (showAddForm && inputRef.current) inputRef.current.focus();
  }, [showAddForm]);

  // ---------------------------
  // CRUD
  // ---------------------------
  const addTodo = async () => {
    if (!newTodo.title.trim()) return alert('Title required');

    const tagList = newTodo.tags ? newTodo.tags.split(',').map(tag => tag.trim()) : [];

    const res = await fetch(`${process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'}/api/v1/todos/`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({...newTodo, tags: tagList}),
    });

    if (!res.ok) return alert('Failed to add todo');

    setNewTodo({ title: '', priority: 'medium', tags: '' });
    setShowAddForm(false);
    fetchTodos();
  };

  const updateTodo = async (id, data) => {
    const tagList = data.tags ? (typeof data.tags === 'string' ? data.tags.split(',').map(tag => tag.trim()) : data.tags) : undefined;
    const updateData = {...data};
    if (tagList) updateData.tags = tagList;

    const res = await fetch(`${process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'}/api/v1/todos/${id}`, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(updateData),
    });

    if (!res.ok) return alert('Update failed');

    setEditingTodoId(null);
    fetchTodos();
  };

  const deleteTodo = async (id) => {
    if (!window.confirm('Are you sure?')) return;

    const res = await fetch(`${process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'}/api/v1/todos/${id}`, { method: 'DELETE' });
    if (!res.ok) return alert('Delete failed');

    fetchTodos();
  };

  const toggleComplete = async (id) => {
    const res = await fetch(`${process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'}/api/v1/todos/${id}/complete`, { method: 'PATCH' });
    if (!res.ok) return alert('Failed');

    fetchTodos();
  };

  // ---------------------------
  // RENDER
  // ---------------------------
  return (
    <div className="container">
      <Head>
        <title>Todo List</title>
        <meta name="description" content="Manage your tasks with AI assistance" />
      </Head>

      <header className="header">
        <h1>Todo List</h1>
        <div className="header-actions">
          <Link href="/chat">
            <button className="btn btn-secondary">
              Open AI Chat
            </button>
          </Link>
          <button className="btn btn-primary" onClick={() => setShowAddForm(true)}>
            Add Todo
          </button>
        </div>
      </header>

      {/* ADD TODO FORM */}
      {showAddForm && (
        <div className="form-container">
          <div className="form-group">
            <label>Title</label>
            <input
              ref={inputRef}
              type="text"
              className="form-input todo-input"
              placeholder="New Todo Title"
              value={newTodo.title}
              onChange={(e) => setNewTodo({ ...newTodo, title: e.target.value })}
            />
          </div>

          <div className="form-group">
            <label>Priority</label>
            <select
              className="form-input todo-priority"
              value={newTodo.priority}
              onChange={(e) => setNewTodo({ ...newTodo, priority: e.target.value })}
            >
              <option value="high">High</option>
              <option value="medium">Medium</option>
              <option value="low">Low</option>
            </select>
          </div>

          <div className="form-group">
            <label>Tags</label>
            <input
              type="text"
              className="form-input"
              placeholder="Comma separated tags"
              value={newTodo.tags}
              onChange={(e) => setNewTodo({ ...newTodo, tags: e.target.value })}
            />
          </div>

          <div className="form-actions">
            <button className="btn btn-primary todo-add-button" onClick={addTodo}>
              Add
            </button>
            <button className="btn btn-secondary" onClick={() => setShowAddForm(false)}>
              Cancel
            </button>
          </div>
        </div>
      )}

      {/* FILTER */}
      <div className="filter-container">
        <div className="form-group">
          <label>Search</label>
          <input
            type="text"
            className="form-input"
            placeholder="Search todos..."
            value={filters.search}
            onChange={(e) => setFilters(prev => ({ ...prev, search: e.target.value }))}
          />
        </div>
        
        <div className="form-group">
          <label>Status</label>
          <select
            className="form-input"
            value={filters.completed === null ? '' : filters.completed ? 'completed' : 'pending'}
            onChange={(e) => setFilters(prev => ({ 
              ...prev, 
              completed: e.target.value === '' ? null : e.target.value === 'completed' 
            }))}
          >
            <option value="">All</option>
            <option value="pending">Pending</option>
            <option value="completed">Completed</option>
          </select>
        </div>
        
        <div className="form-group">
          <label>Priority</label>
          <select
            className="form-input"
            value={filters.priority || ''}
            onChange={(e) => setFilters(prev => ({ 
              ...prev, 
              priority: e.target.value || null 
            }))}
          >
            <option value="">All</option>
            <option value="high">High</option>
            <option value="medium">Medium</option>
            <option value="low">Low</option>
          </select>
        </div>
        
        <div className="form-group">
          <label>Sort</label>
          <select
            className="form-input"
            value={filters.sort}
            onChange={(e) => setFilters(prev => ({ ...prev, sort: e.target.value }))}
          >
            <option value="id">ID</option>
            <option value="title">Title</option>
            <option value="priority">Priority</option>
          </select>
        </div>
        
        <div className="form-group">
          <label>Order</label>
          <select
            className="form-input"
            value={filters.order}
            onChange={(e) => setFilters(prev => ({ ...prev, order: e.target.value }))}
          >
            <option value="asc">Ascending</option>
            <option value="desc">Descending</option>
          </select>
        </div>
      </div>

      {/* LOADING & ERROR */}
      {loading && <div className="loading">Loading todos...</div>}
      {error && <div className="error">Error: {error}</div>}

      {/* TODO LIST */}
      <div className="todo-list">
        {todos.length === 0 && !loading ? (
          <p>No todos found</p>
        ) : (
          todos.map((todo) => (
            <div key={todo.id} className={`todo-item ${todo.completed ? 'completed' : ''}`}>
              <input
                type="checkbox"
                className="todo-checkbox"
                checked={todo.completed}
                onChange={() => toggleComplete(todo.id)}
              />

              <div className="todo-content">
                {editingTodoId === todo.id ? (
                  <>
                    <input
                      type="text"
                      className="form-input"
                      value={editingTodo.title}
                      onChange={(e) => setEditingTodo({ ...editingTodo, title: e.target.value })}
                    />
                    <select
                      className="form-input"
                      value={editingTodo.priority}
                      onChange={(e) => setEditingTodo({ ...editingTodo, priority: e.target.value })}
                    >
                      <option value="high">High</option>
                      <option value="medium">Medium</option>
                      <option value="low">Low</option>
                    </select>
                    <input
                      type="text"
                      className="form-input"
                      value={editingTodo.tags}
                      onChange={(e) => setEditingTodo({ ...editingTodo, tags: e.target.value })}
                    />
                    <div className="todo-actions">
                      <button className="btn btn-primary" 
                        onClick={() => updateTodo(todo.id, {
                          ...editingTodo,
                          tags: editingTodo.tags ? editingTodo.tags.split(',').map(tag => tag.trim()) : []
                        })}>
                        Save
                      </button>
                      <button className="btn btn-secondary" onClick={() => setEditingTodoId(null)}>
                        Cancel
                      </button>
                    </div>
                  </>
                ) : (
                  <>
                    <h3 className={todo.completed ? 'completed-title' : ''}>{todo.title}</h3>
                    <span className={`priority priority-${todo.priority}`}>{todo.priority}</span>
                    {todo.tags && Array.isArray(todo.tags) && 
                      todo.tags.map((t, index) => (
                        <span key={index} className="tag">
                          {t}
                        </span>
                      ))}
                    {todo.tags && typeof todo.tags === 'string' && 
                      todo.tags.split(',').map((t, index) => (
                        <span key={index} className="tag">
                          {t.trim()}
                        </span>
                      ))}
                    <div className="todo-actions">
                      <button
                        className="btn btn-secondary"
                        onClick={() => {
                          setEditingTodoId(todo.id);
                          setEditingTodo({ 
                            title: todo.title, 
                            priority: todo.priority, 
                            tags: Array.isArray(todo.tags) ? todo.tags.join(', ') : todo.tags || ''
                          });
                        }}
                      >
                        Edit
                      </button>
                      <button className="btn btn-danger" onClick={() => deleteTodo(todo.id)}>
                        Delete
                      </button>
                    </div>
                  </>
                )}
              </div>
            </div>
          ))
        )}
      </div>

      <style jsx global>{`
        body {
          margin: 0;
          padding: 20px;
          font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, 'Open Sans', 'Helvetica Neue', sans-serif;
          background-color: #f5f7fa;
        }
        
        .container {
          max-width: 800px;
          margin: 0 auto;
          background: white;
          border-radius: 8px;
          box-shadow: 0 2px 10px rgba(0,0,0,0.1);
          padding: 20px;
        }
        
        .header {
          display: flex;
          justify-content: space-between;
          align-items: center;
          margin-bottom: 20px;
          padding-bottom: 15px;
          border-bottom: 1px solid #eee;
        }
        
        .header h1 {
          margin: 0;
          color: #2c3e50;
        }
        
        .header-actions {
          display: flex;
          gap: 10px;
        }
        
        .btn {
          padding: 8px 16px;
          border: none;
          border-radius: 4px;
          cursor: pointer;
          font-size: 14px;
          text-decoration: none;
          display: inline-block;
        }
        
        .btn-primary {
          background-color: #3498db;
          color: white;
        }
        
        .btn-primary:hover {
          background-color: #2980b9;
        }
        
        .btn-secondary {
          background-color: #95a5a6;
          color: white;
        }
        
        .btn-secondary:hover {
          background-color: #7f8c8d;
        }
        
        .btn-danger {
          background-color: #e74c3c;
          color: white;
        }
        
        .btn-danger:hover {
          background-color: #c0392b;
        }
        
        .form-container {
          background: #f8f9fa;
          padding: 20px;
          border-radius: 8px;
          margin-bottom: 20px;
        }
        
        .form-group {
          margin-bottom: 15px;
        }
        
        .form-group label {
          display: block;
          margin-bottom: 5px;
          font-weight: bold;
          color: #2c3e50;
        }
        
        .form-input {
          width: 100%;
          padding: 8px 12px;
          border: 1px solid #ddd;
          border-radius: 4px;
          font-size: 14px;
        }
        
        .form-input:focus {
          outline: none;
          border-color: #3498db;
          box-shadow: 0 0 0 2px rgba(52, 152, 219, 0.2);
        }
        
        .form-actions {
          display: flex;
          gap: 10px;
          justify-content: flex-end;
        }
        
        .filter-container {
          display: grid;
          grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
          gap: 15px;
          margin-bottom: 20px;
          padding: 15px;
          background: #f8f9fa;
          border-radius: 8px;
        }
        
        .loading, .error {
          text-align: center;
          padding: 20px;
          border-radius: 4px;
        }
        
        .loading {
          background-color: #d6eaf8;
          color: #2980b9;
        }
        
        .error {
          background-color: #fadbd8;
          color: #c0392b;
        }
        
        .todo-list {
          margin-top: 20px;
        }
        
        .todo-item {
          display: flex;
          align-items: center;
          padding: 15px;
          border: 1px solid #eee;
          border-radius: 8px;
          margin-bottom: 10px;
          background: white;
        }
        
        .todo-item.completed {
          opacity: 0.7;
          background-color: #f8f9fa;
        }
        
        .todo-checkbox {
          margin-right: 15px;
        }
        
        .todo-content {
          flex: 1;
          display: flex;
          flex-wrap: wrap;
          align-items: center;
          gap: 10px;
        }
        
        .todo-content h3 {
          margin: 0;
          flex: 1;
        }
        
        .completed-title {
          text-decoration: line-through;
          color: #95a5a6;
        }
        
        .priority {
          padding: 3px 8px;
          border-radius: 12px;
          font-size: 12px;
          font-weight: bold;
          color: white;
        }
        
        .priority-high {
          background-color: #e74c3c;
        }
        
        .priority-medium {
          background-color: #f39c12;
        }
        
        .priority-low {
          background-color: #2ecc71;
        }
        
        .tag {
          background-color: #3498db;
          color: white;
          padding: 2px 8px;
          border-radius: 12px;
          font-size: 12px;
        }
        
        .todo-actions {
          display: flex;
          gap: 8px;
          margin-left: auto;
        }
        
        @media (max-width: 600px) {
          .header {
            flex-direction: column;
            align-items: flex-start;
            gap: 10px;
          }
          
          .todo-content {
            flex-direction: column;
            align-items: flex-start;
          }
          
          .todo-actions {
            width: 100%;
            justify-content: flex-end;
          }
        }
      `}</style>
    </div>
  );
}