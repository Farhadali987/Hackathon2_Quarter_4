"""
Specialized ChatKit Todo UI Generator Agent for the Todo Application
Generates dynamic UI components for the chat-based todo interface
"""

import json
from typing import Dict, Any, List, Optional
from jinja2 import Template
from datetime import datetime


class ChatKitTodoUIGenerator:
    """
    Specialized UI Generator Agent that creates dynamic chat-based interfaces for todo management
    Generates React components and UI elements based on conversation context and user preferences
    """

    def __init__(self):
        self.templates = {
            "chat_container": """
<div className="chat-container {{ container_class }}">
  <div className="chat-header">
    <h2>{{ title }}</h2>
    <div className="chat-actions">
      <button onClick={startNewConversation} className="btn btn-primary">New Chat</button>
      <button onClick={toggleVoiceMode} className="btn btn-secondary">Voice Mode</button>
    </div>
  </div>
  
  <div className="chat-messages" ref={messagesEndRef}>
    {% for message in messages %}
    <div className="message {{ message.role }}-message">
      <div className="message-content">{{ message.content }}</div>
      <div className="message-meta">
        <span className="timestamp">{{ message.timestamp }}</span>
        {% if message.action_taken %}
        <span className="action-tag">{{ message.action_taken }}</span>
        {% endif %}
      </div>
    </div>
    {% endfor %}
  </div>
  
  <div className="chat-input-area">
    <textarea 
      value={inputValue} 
      onChange={handleInputChange}
      placeholder="{{ input_placeholder }}"
      className="chat-input"
    />
    <div className="input-actions">
      <button onClick={handleSendMessage} disabled={!inputValue.trim()} className="btn btn-primary">
        Send
      </button>
      <button onClick={handleVoiceInput} className="btn btn-secondary">
        🎤
      </button>
    </div>
  </div>
</div>
""",
            "todo_card": """
<div className="todo-card {{ priority_class }}" data-todo-id="{{ todo_id }}">
  <div className="todo-header">
    <h3 className="todo-title">{{ title }}</h3>
    <div className="todo-actions">
      <button onClick={() => toggleComplete({{ todo_id }})} className="btn {{ completion_class }}">
        {{ completion_label }}
      </button>
      <button onClick={() => editTodo({{ todo_id }})} className="btn btn-secondary">Edit</button>
      <button onClick={() => deleteTodo({{ todo_id }})} className="btn btn-danger">Delete</button>
    </div>
  </div>
  {% if description %}
  <p className="todo-description">{{ description }}</p>
  {% endif %}
  <div className="todo-meta">
    {% if due_date %}
    <span className="due-date">Due: {{ due_date }}</span>
    {% endif %}
    <span className="priority-badge">{{ priority }}</span>
    {% if tags %}
    <div className="tags">
      {% for tag in tags %}
      <span className="tag">{{ tag }}</span>
      {% endfor %}
    </div>
    {% endif %}
  </div>
</div>
""",
            "todo_list": """
<div className="todo-list-container">
  <div className="list-controls">
    <select onChange={handleFilterChange} value={filter}>
      <option value="all">All Todos</option>
      <option value="pending">Pending</option>
      <option value="in-progress">In Progress</option>
      <option value="completed">Completed</option>
    </select>
    <select onChange={handleSortChange} value={sort}>
      <option value="created_at:desc">Newest First</option>
      <option value="due_date:asc">Due Soon</option>
      <option value="priority:desc">Highest Priority</option>
    </select>
  </div>
  
  <div className="todo-list">
    {% for todo in todos %}
    {{ render_todo_card(todo) }}
    {% endfor %}
  </div>
  
  {% if show_pagination %}
  <div className="pagination">
    <button onClick={() => goToPage(currentPage - 1)} disabled={currentPage === 1}>Previous</button>
    <span>Page {{ currentPage }} of {{ totalPages }}</span>
    <button onClick={() => goToPage(currentPage + 1)} disabled={currentPage === totalPages}>Next</button>
  </div>
  {% endif %}
</div>
""",
            "action_confirmation": """
<div className="confirmation-modal">
  <div className="modal-content">
    <h3>Action Confirmation</h3>
    <p>Are you sure you want to {{ action }}?</p>
    <p><strong>{{ item_description }}</strong></p>
    
    <div className="modal-actions">
      <button onClick={confirmAction} className="btn btn-primary">Yes, {{ action }}</button>
      <button onClick={cancelAction} className="btn btn-secondary">Cancel</button>
    </div>
  </div>
</div>
""",
            "voice_input_indicator": """
<div className="voice-input-indicator {{ status_class }}">
  <div className="voice-animation">
    <div className="wave"></div>
    <div className="wave delay-1"></div>
    <div className="wave delay-2"></div>
  </div>
  <p>{{ status_message }}</p>
  <button onClick={stopListening} className="btn btn-danger">Stop</button>
</div>
"""
        }

    def generate_chat_interface(self, 
                               title: str = "Todo Assistant Chat",
                               messages: List[Dict[str, Any]] = None,
                               input_placeholder: str = "Type your todo command...",
                               container_class: str = "") -> str:
        """
        Generate a chat interface component for todo management
        """
        if messages is None:
            messages = []

        template = Template(self.templates["chat_container"])
        return template.render(
            title=title,
            messages=messages,
            input_placeholder=input_placeholder,
            container_class=container_class
        )

    def generate_todo_card(self, 
                          todo_id: str,
                          title: str,
                          description: str = "",
                          priority: str = "medium",
                          due_date: str = "",
                          tags: List[str] = None,
                          status: str = "pending") -> str:
        """
        Generate a todo card component
        """
        if tags is None:
            tags = []

        # Determine CSS classes based on priority
        priority_classes = {
            "low": "todo-card-low",
            "medium": "todo-card-medium", 
            "high": "todo-card-high",
            "urgent": "todo-card-urgent"
        }
        
        completion_classes = {
            "completed": "btn-completed",
            "pending": "btn-pending",
            "in-progress": "btn-in-progress"
        }
        
        completion_labels = {
            "completed": "Completed",
            "pending": "Mark Complete",
            "in-progress": "In Progress"
        }

        template = Template(self.templates["todo_card"])
        return template.render(
            todo_id=todo_id,
            title=title,
            description=description,
            priority=priority,
            due_date=due_date,
            tags=tags,
            priority_class=priority_classes.get(priority, "todo-card-medium"),
            completion_class=completion_classes.get(status, "btn-pending"),
            completion_label=completion_labels.get(status, "Mark Complete")
        )

    def generate_todo_list(self,
                          todos: List[Dict[str, Any]] = None,
                          filter_option: str = "all",
                          sort_option: str = "created_at:desc",
                          current_page: int = 1,
                          total_pages: int = 1) -> str:
        """
        Generate a todo list component with filtering and sorting
        """
        if todos is None:
            todos = []

        template = Template(self.templates["todo_list"])
        return template.render(
            todos=todos,
            filter=filter_option,
            sort=sort_option,
            currentPage=current_page,
            totalPages=total_pages,
            show_pagination=total_pages > 1
        )

    def generate_action_confirmation(self, 
                                    action: str,
                                    item_description: str) -> str:
        """
        Generate an action confirmation modal
        """
        template = Template(self.templates["action_confirmation"])
        return template.render(
            action=action,
            item_description=item_description
        )

    def generate_voice_input_indicator(self, 
                                      status: str = "listening",
                                      status_message: str = "Listening... Speak now") -> str:
        """
        Generate a voice input indicator component
        """
        status_classes = {
            "listening": "recording",
            "processing": "processing",
            "idle": "idle"
        }

        template = Template(self.templates["voice_input_indicator"])
        return template.render(
            status_class=status_classes.get(status, "idle"),
            status_message=status_message
        )

    def generate_dynamic_ui_from_context(self, 
                                        conversation_context: Dict[str, Any],
                                        user_preferences: Dict[str, Any] = None) -> Dict[str, str]:
        """
        Generate UI components dynamically based on conversation context and user preferences
        """
        if user_preferences is None:
            user_preferences = {}

        ui_components = {}

        # Generate chat interface based on context
        title = conversation_context.get("title", "Todo Assistant")
        messages = conversation_context.get("messages", [])
        
        ui_components["chat_interface"] = self.generate_chat_interface(
            title=title,
            messages=messages,
            input_placeholder=user_preferences.get("input_placeholder", "Type your todo command...")
        )

        # Generate todo list if context includes todos
        if "todos" in conversation_context:
            ui_components["todo_list"] = self.generate_todo_list(
                todos=conversation_context["todos"],
                filter_option=conversation_context.get("filter", "all"),
                sort_option=conversation_context.get("sort", "created_at:desc"),
                current_page=conversation_context.get("current_page", 1),
                total_pages=conversation_context.get("total_pages", 1)
            )

        # Generate quick action buttons based on recent actions
        recent_actions = conversation_context.get("recent_actions", [])
        if recent_actions:
            # Create quick action buttons for common tasks
            quick_actions_html = '<div class="quick-actions">'
            for action in recent_actions[:3]:  # Limit to 3 quick actions
                quick_actions_html += f'<button class="quick-action-btn" data-action="{action}">{action.title()}</button>'
            quick_actions_html += '</div>'
            
            ui_components["quick_actions"] = quick_actions_html

        # Generate contextual help based on conversation state
        current_intent = conversation_context.get("current_intent", "")
        if current_intent:
            help_text = self._get_help_text_for_intent(current_intent)
            ui_components["contextual_help"] = f'<div class="contextual-help">{help_text}</div>'

        return ui_components

    def _get_help_text_for_intent(self, intent: str) -> str:
        """
        Get contextual help text based on the current intent
        """
        help_texts = {
            "create_todo": "To create a new todo, say something like 'Add a task to buy groceries' or 'Create a high priority task to finish the report by Friday'",
            "update_todo": "To update a todo, say something like 'Update the grocery task to be high priority' or 'Change the due date of the report to next Monday'",
            "complete_todo": "To mark a todo as complete, say something like 'Mark the grocery task as complete' or 'Finish the meeting with John'",
            "delete_todo": "To delete a todo, say something like 'Delete the old task' or 'Remove the cancelled meeting'",
            "search_todos": "To search your todos, say something like 'Show me all urgent tasks' or 'Find tasks related to the project'"
        }
        
        return help_texts.get(intent, "Tell me what you'd like to do with your todos. I can help you create, update, complete, or search your tasks.")

    def generate_responsive_layout(self, 
                                  layout_type: str = "chat_and_list",
                                  sidebar_collapsed: bool = False) -> str:
        """
        Generate a responsive layout that adapts to different screen sizes
        """
        if layout_type == "chat_and_list":
            layout_html = f"""
            <div className="responsive-layout {{ 'sidebar-collapsed': {sidebar_collapsed} }}">
                <div className="sidebar {{ 'collapsed': {sidebar_collapsed} }}">
                    <div className="sidebar-content">
                        {{ render_todo_list() }}
                    </div>
                    <button className="sidebar-toggle" onClick={toggleSidebar}>
                        {{ {sidebar_collapsed} ? '→' : '←' }}
                    </button>
                </div>
                <div className="main-content">
                    {{ render_chat_interface() }}
                </div>
            </div>
            """
        elif layout_type == "tabbed":
            layout_html = """
            <div className="tabbed-layout">
                <div className="tabs">
                    <button className="tab {{ activeTab === 'chat' ? 'active' : '' }}" onClick={() => setActiveTab('chat')}>
                        Chat
                    </button>
                    <button className="tab {{ activeTab === 'todos' ? 'active' : '' }}" onClick={() => setActiveTab('todos')}>
                        My Todos
                    </button>
                    <button className="tab {{ activeTab === 'analytics' ? 'active' : '' }}" onClick={() => setActiveTab('analytics')}>
                        Analytics
                    </button>
                </div>
                <div className="tab-content">
                    {{ activeTab === 'chat' && render_chat_interface() }}
                    {{ activeTab === 'todos' && render_todo_list() }}
                    {{ activeTab === 'analytics' && render_analytics() }}
                </div>
            </div>
            """
        else:
            layout_html = """
            <div className="single-column-layout">
                {{ render_chat_interface() }}
                <hr />
                {{ render_todo_list() }}
            </div>
            """

        return layout_html

    def generate_theme_css(self, 
                          theme: str = "default",
                          primary_color: str = "#6366f1",
                          secondary_color: str = "#8b5cf6") -> str:
        """
        Generate CSS for different themes
        """
        themes = {
            "default": f"""
            :root {{
                --primary-color: {primary_color};
                --secondary-color: {secondary_color};
                --background-color: #ffffff;
                --text-color: #1f2937;
                --border-color: #e5e7eb;
                --success-color: #10b981;
                --warning-color: #f59e0b;
                --danger-color: #ef4444;
            }}
            """,
            "dark": f"""
            :root {{
                --primary-color: {primary_color};
                --secondary-color: {secondary_color};
                --background-color: #111827;
                --text-color: #f9fafb;
                --border-color: #374151;
                --success-color: #10b981;
                --warning-color: #f59e0b;
                --danger-color: #ef4444;
            }}
            """,
            "light_blue": f"""
            :root {{
                --primary-color: #3b82f6;
                --secondary-color: #60a5fa;
                --background-color: #f0f9ff;
                --text-color: #1e3a8a;
                --border-color: #bae6fd;
                --success-color: #0ea5e9;
                --warning-color: #f97316;
                --danger-color: #dc2626;
            }}
            """
        }
        
        return themes.get(theme, themes["default"])