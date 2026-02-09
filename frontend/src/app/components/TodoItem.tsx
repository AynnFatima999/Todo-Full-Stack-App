import { useState, useRef, useEffect } from 'react';
import { Todo, TodoUpdate } from '../../types/todo';
import { toggleTodo, updateTodo, deleteTodo } from '../lib/todoApi';

interface TodoItemProps {
  todo: Todo;
  onUpdate: (updatedTodo: Todo) => void;
  onDelete: (id: string) => void;
}

export default function TodoItem({ todo, onUpdate, onDelete }: TodoItemProps) {
  const [isEditing, setIsEditing] = useState(false);
  const [editText, setEditText] = useState(todo.title);
  const [loading, setLoading] = useState(false);
  const [isDeleting, setIsDeleting] = useState(false);
  const inputRef = useRef<HTMLInputElement>(null);

  useEffect(() => {
    if (isEditing && inputRef.current) {
      inputRef.current.focus();
    }
  }, [isEditing]);

  const handleToggle = async () => {
    if (loading) return;

    try {
      setLoading(true);
      const updatedTodo = await toggleTodo(todo.id);
      onUpdate(updatedTodo);
    } catch (error) {
      console.error('Error toggling task:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleSaveEdit = async () => {
    if (loading || !editText.trim()) return;

    try {
      setLoading(true);
      const updateData: TodoUpdate = { title: editText.trim() };
      const updatedTodo = await updateTodo(todo.id, updateData);
      onUpdate(updatedTodo);
      setIsEditing(false);
    } catch (error) {
      console.error('Error updating task:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleDelete = async () => {
    if (loading || isDeleting) return;

    try {
      setIsDeleting(true);
      await deleteTodo(todo.id);
      // Animation effect will be handled by parent component removal
    } catch (error) {
      console.error('Error deleting task:', error);
      setIsDeleting(false);
    }
  };

  const handleKeyDown = (e: React.KeyboardEvent) => {
    if (e.key === 'Enter') {
      handleSaveEdit();
    } else if (e.key === 'Escape') {
      setEditText(todo.title);
      setIsEditing(false);
    }
  };

  if (isDeleting) {
    return (
      <div className="p-4 rounded-xl bg-gradient-to-r from-red-50 to-pink-50 border border-red-400 animate-pulse opacity-70">
        <div className="flex items-center justify-between">
          <div className="flex items-center">
            <div className="h-5 w-5 bg-gray-300 rounded animate-pulse mr-3"></div>
            <div className="h-4 bg-gray-300 rounded animate-pulse flex-1"></div>
          </div>
          <div className="flex space-x-2">
            <div className="h-6 w-12 bg-gray-300 rounded animate-pulse"></div>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className={`
      p-4 rounded-xl border transition-all duration-200 hover:shadow-md
      ${todo.is_completed
        ? 'bg-gradient-to-r from-green-50 to-emerald-50 border-green-200'
        : 'bg-gradient-to-r from-white to-gray-50 border-gray-200'
      }
      ${loading ? 'opacity-70' : ''}
    `}>
      <div className="flex items-center justify-between">
        <div className="flex items-center flex-1 min-w-0">
          <button
            onClick={handleToggle}
            disabled={loading}
            className={`
              h-6 w-6 flex items-center justify-center rounded-full border-2 mr-3 flex-shrink-0 transition-all duration-200
              ${todo.is_completed
                ? 'bg-gradient-to-r from-green-400 to-emerald-500 border-green-400 text-white'
                : 'border-gray-300 hover:border-indigo-400 hover:bg-indigo-50'
              }
              ${loading ? 'cursor-not-allowed' : 'cursor-pointer'}
            `}
          >
            {todo.is_completed && (
              <svg className="w-4 h-4" fill="currentColor" viewBox="0 0 20 20">
                <path fillRule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clipRule="evenodd" />
              </svg>
            )}
          </button>

          {isEditing ? (
            <input
              ref={inputRef}
              type="text"
              value={editText}
              onChange={(e) => setEditText(e.target.value)}
              onKeyDown={handleKeyDown}
              disabled={loading}
              className="flex-1 px-3 py-1 border border-indigo-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-indigo-500 bg-white/90 text-black"
            />
          ) : (
            <div
              onClick={() => !loading && setIsEditing(true)}
              className={`
                flex-1 min-w-0 cursor-pointer transition-colors duration-200
                ${todo.is_completed
                  ? 'text-gray-500 line-through decoration-gray-400'
                  : 'text-gray-800 hover:text-indigo-600'
                }
                ${loading ? 'cursor-not-allowed' : ''}
              `}
            >
              <span className="truncate block">{todo.title}</span>
            </div>
          )}
        </div>

        <div className="flex items-center space-x-2 ml-4">
          {isEditing ? (
            <div className="flex space-x-2">
              <button
                onClick={handleSaveEdit}
                disabled={loading || !editText.trim()}
                className={`
                  px-3 py-1.5 rounded-lg text-sm font-medium transition-all duration-200
                  ${loading || !editText.trim()
                    ? 'bg-gray-200 text-gray-500 cursor-not-allowed'
                    : 'bg-green-500 text-white hover:bg-green-600 shadow-md hover:shadow-lg'
                  }
                `}
              >
                Save
              </button>
              <button
                onClick={() => {
                  setEditText(todo.title);
                  setIsEditing(false);
                }}
                disabled={loading}
                className="px-3 py-1.5 rounded-lg text-sm font-medium text-gray-600 bg-gray-200 hover:bg-gray-300 transition-colors duration-200"
              >
                Cancel
              </button>
            </div>
          ) : (
            <div className="flex items-center space-x-1">
              <button
                onClick={() => setIsEditing(true)}
                disabled={loading}
                className={`
                  p-2 rounded-lg transition-all duration-200
                  ${loading
                    ? 'text-gray-400 cursor-not-allowed'
                    : 'text-indigo-600 hover:bg-indigo-100 hover:text-indigo-700'
                  }
                `}
                title="Edit task"
              >
                <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z" />
                </svg>
              </button>

              <button
                onClick={handleDelete}
                disabled={loading}
                className={`
                  p-2 rounded-lg transition-all duration-200
                  ${loading
                    ? 'text-gray-400 cursor-not-allowed'
                    : 'text-red-500 hover:bg-red-100 hover:text-red-600'
                  }
                `}
                title="Delete task"
              >
                <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
                </svg>
              </button>
            </div>
          )}
        </div>
      </div>

      {todo.description && (
        <div className={`mt-2 text-sm text-gray-600 ${todo.is_completed ? 'text-gray-500' : ''}`}>
          {todo.description}
        </div>
      )}

      <div className="mt-2 text-xs text-gray-500 flex justify-between">
        <span>Created: {new Date(todo.created_at).toLocaleDateString()}</span>
        {todo.updated_at !== todo.created_at && (
          <span>Updated: {new Date(todo.updated_at).toLocaleDateString()}</span>
        )}
      </div>
    </div>
  );
}