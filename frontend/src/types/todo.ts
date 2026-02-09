export interface Todo {
  id: string;
  title: string;
  description?: string;
  is_completed: boolean;
  user_id: string;
  due_date?: string; // ISO string format
  created_at: string; // ISO string format
  updated_at: string; // ISO string format
}

export interface TodoCreate {
  title: string;
  description?: string;
  due_date?: string; // ISO string format
}

export interface TodoUpdate {
  title?: string;
  description?: string;
  is_completed?: boolean;
  due_date?: string; // ISO string format
}