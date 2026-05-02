const baseUrl = window.location.origin;

const authModeInput = document.getElementById('authMode');
const loginTab = document.getElementById('loginTab');
const registerTab = document.getElementById('registerTab');
const authForm = document.getElementById('authForm');
const usernameInput = document.getElementById('username');
const emailInput = document.getElementById('email');
const passwordInput = document.getElementById('password');
const messageBox = document.getElementById('messageBox');

const taskForm = document.getElementById('taskForm');
const taskTitle = document.getElementById('taskTitle');
const taskDescription = document.getElementById('taskDescription');
const taskDeadline = document.getElementById('taskDeadline');
const taskList = document.getElementById('taskList');
const errorForm = document.getElementById('errorForm');
const errorTitle = document.getElementById('errorTitle');
const errorDescription = document.getElementById('errorDescription');
const errorSolution = document.getElementById('errorSolution');
const errorList = document.getElementById('errorList');
const logoutBtn = document.getElementById('logoutBtn');
const totalTasks = document.getElementById('totalTasks');
const completedTasks = document.getElementById('completedTasks');
const pendingTasks = document.getElementById('pendingTasks');
const productivity = document.getElementById('productivity');
const suggestionText = document.getElementById('suggestionText');

const showMessage = (message, type = 'success') => {
  if (!messageBox) return;
  messageBox.textContent = message;
  messageBox.className = `message-box show ${type === 'success' ? 'message-success' : 'message-error'}`;
  setTimeout(() => {
    messageBox.className = 'message-box';
  }, 4000);
};

const setMode = mode => {
  if (!authModeInput) return;
  authModeInput.value = mode;
  if (!usernameInput) return;
  if (mode === 'register') {
    usernameInput.parentElement.style.display = 'block';
    loginTab.classList.remove('active');
    registerTab.classList.add('active');
  } else {
    usernameInput.parentElement.style.display = 'none';
    registerTab.classList.remove('active');
    loginTab.classList.add('active');
  }
};

const getToken = () => localStorage.getItem('smartDevToken');

const authHeader = () => ({
  Authorization: `Bearer ${getToken()}`,
  'Content-Type': 'application/json'
});

const redirectToDashboard = () => {
  window.location.href = 'dashboard.html';
};

const handleAuthSubmit = async event => {
  event.preventDefault();
  const mode = authModeInput.value;
  const email = emailInput.value.trim();
  const password = passwordInput.value.trim();
  const username = usernameInput.value.trim();

  if (!email || !password || (mode === 'register' && !username)) {
    return showMessage('Please fill in all required fields.', 'error');
  }

  try {
    const response = await fetch(`${baseUrl}/api/auth/${mode}`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ username, email, password })
    });
    const data = await response.json();

    if (!response.ok) {
      return showMessage(data.message || 'Authentication failed', 'error');
    }

    if (mode === 'login') {
      localStorage.setItem('smartDevToken', data.token);
      showMessage('Login successful', 'success');
      setTimeout(redirectToDashboard, 600);
    } else {
      showMessage('Registration successful. Please login.', 'success');
      setMode('login');
    }
  } catch (error) {
    showMessage('Unable to connect to server', 'error');
  }
};

const verifyAuth = () => {
  const token = getToken();
  if (!token) {
    window.location.href = '/';
  }
};

const fetchDashboard = async () => {
  try {
    const response = await fetch(`${baseUrl}/api/dashboard`, { headers: authHeader() });
    const data = await response.json();
    if (!response.ok) {
      return showMessage(data.message || 'Failed to load dashboard', 'error');
    }
    if (totalTasks) totalTasks.textContent = data.totalTasks;
    if (completedTasks) completedTasks.textContent = data.completedTasks;
    if (pendingTasks) pendingTasks.textContent = data.pendingTasks;
    if (productivity) productivity.textContent = `${data.productivity}%`;
    if (suggestionText) suggestionText.textContent = data.suggestion;
  } catch (error) {
    showMessage('Unable to load dashboard', 'error');
  }
};

const renderTasks = tasks => {
  if (!taskList) return;
  if (!tasks.length) {
    taskList.innerHTML = '<p>No tasks found. Add one above.</p>';
    return;
  }

  taskList.innerHTML = tasks
    .map(task => `
      <div class="task-item">
        <header>
          <h3>${task.title}</h3>
          <span>${task.status}</span>
        </header>
        <p>${task.description}</p>
        <p><strong>Deadline:</strong> ${new Date(task.deadline).toLocaleDateString()}</p>
        <div class="action-group">
          <button class="complete" data-id="${task._id}" data-status="${task.status === 'pending' ? 'completed' : 'pending'}">
            ${task.status === 'pending' ? 'Mark Completed' : 'Mark Pending'}
          </button>
          <button class="delete" data-id="${task._id}">Delete</button>
        </div>
      </div>
    `)
    .join('');
};

const renderErrors = logs => {
  if (!errorList) return;
  if (!logs.length) {
    errorList.innerHTML = '<p>No error logs created yet.</p>';
    return;
  }

  errorList.innerHTML = logs
    .map(log => `
      <div class="error-item">
        <header>
          <h3>${log.title}</h3>
          <button class="delete" data-id="${log._id}">Delete</button>
        </header>
        <p>${log.description}</p>
        <p><strong>Solution:</strong> ${log.solution}</p>
        <p class="timestamp">Logged: ${new Date(log.createdAt).toLocaleString()}</p>
      </div>
    `)
    .join('');
};

const loadTasks = async () => {
  try {
    const response = await fetch(`${baseUrl}/api/tasks`, { headers: authHeader() });
    const data = await response.json();
    if (!response.ok) {
      return showMessage(data.message || 'Failed to load tasks', 'error');
    }
    renderTasks(data);
  } catch (error) {
    showMessage('Unable to load tasks', 'error');
  }
};

const loadErrorLogs = async () => {
  try {
    const response = await fetch(`${baseUrl}/api/errors`, { headers: authHeader() });
    const data = await response.json();
    if (!response.ok) {
      return showMessage(data.message || 'Failed to load error logs', 'error');
    }
    renderErrors(data);
  } catch (error) {
    showMessage('Unable to load error logs', 'error');
  }
};

const createTask = async event => {
  event.preventDefault();
  if (!taskTitle.value || !taskDescription.value || !taskDeadline.value) {
    return showMessage('Please complete all task fields.', 'error');
  }

  try {
    const response = await fetch(`${baseUrl}/api/tasks`, {
      method: 'POST',
      headers: authHeader(),
      body: JSON.stringify({
        title: taskTitle.value,
        description: taskDescription.value,
        deadline: taskDeadline.value
      })
    });
    const data = await response.json();
    if (!response.ok) {
      return showMessage(data.message || 'Unable to create task', 'error');
    }
    showMessage(data.message, 'success');
    taskForm.reset();
    fetchDashboard();
    loadTasks();
  } catch (error) {
    showMessage('Unable to create task', 'error');
  }
};

const createErrorLog = async event => {
  event.preventDefault();
  if (!errorTitle.value || !errorDescription.value || !errorSolution.value) {
    return showMessage('Please complete all error log fields.', 'error');
  }

  try {
    const response = await fetch(`${baseUrl}/api/errors`, {
      method: 'POST',
      headers: authHeader(),
      body: JSON.stringify({
        title: errorTitle.value,
        description: errorDescription.value,
        solution: errorSolution.value
      })
    });
    const data = await response.json();
    if (!response.ok) {
      return showMessage(data.message || 'Unable to create error log', 'error');
    }
    showMessage(data.message, 'success');
    errorForm.reset();
    loadErrorLogs();
  } catch (error) {
    showMessage('Unable to create error log', 'error');
  }
};

const updateTaskStatus = async (taskId, status) => {
  try {
    const response = await fetch(`${baseUrl}/api/tasks/${taskId}`, {
      method: 'PUT',
      headers: authHeader(),
      body: JSON.stringify({ status })
    });
    const data = await response.json();
    if (!response.ok) {
      return showMessage(data.message || 'Unable to update task', 'error');
    }
    showMessage(data.message, 'success');
    fetchDashboard();
    loadTasks();
  } catch (error) {
    showMessage('Unable to update task', 'error');
  }
};

const deleteTask = async taskId => {
  try {
    const response = await fetch(`${baseUrl}/api/tasks/${taskId}`, {
      method: 'DELETE',
      headers: authHeader()
    });
    const data = await response.json();
    if (!response.ok) {
      return showMessage(data.message || 'Unable to delete task', 'error');
    }
    showMessage(data.message, 'success');
    fetchDashboard();
    loadTasks();
  } catch (error) {
    showMessage('Unable to delete task', 'error');
  }
};

const deleteErrorLog = async logId => {
  try {
    const response = await fetch(`${baseUrl}/api/errors/${logId}`, {
      method: 'DELETE',
      headers: authHeader()
    });
    const data = await response.json();
    if (!response.ok) {
      return showMessage(data.message || 'Unable to delete error log', 'error');
    }
    showMessage(data.message, 'success');
    loadErrorLogs();
  } catch (error) {
    showMessage('Unable to delete error log', 'error');
  }
};

const handleTaskListClick = event => {
  const button = event.target.closest('button');
  if (!button) return;

  const taskId = button.dataset.id;
  if (button.classList.contains('complete')) {
    const status = button.dataset.status;
    updateTaskStatus(taskId, status);
  }

  if (button.classList.contains('delete')) {
    deleteTask(taskId);
  }
};

const handleErrorListClick = event => {
  const button = event.target.closest('button');
  if (!button) return;

  const logId = button.dataset.id;
  if (button.classList.contains('delete')) {
    deleteErrorLog(logId);
  }
};

const handleLogout = () => {
  localStorage.removeItem('smartDevToken');
  window.location.href = '/';
};

if (loginTab) {
  loginTab.addEventListener('click', () => setMode('login'));
}

if (registerTab) {
  registerTab.addEventListener('click', () => setMode('register'));
}

if (authForm) {
  authForm.addEventListener('submit', handleAuthSubmit);
  setMode('login');
}

if (logoutBtn) {
  logoutBtn.addEventListener('click', handleLogout);
}

if (taskForm) {
  taskForm.addEventListener('submit', createTask);
}

if (taskList) {
  taskList.addEventListener('click', handleTaskListClick);
}

if (errorForm) {
  errorForm.addEventListener('submit', createErrorLog);
}

if (errorList) {
  errorList.addEventListener('click', handleErrorListClick);
}

if (window.location.pathname.endsWith('dashboard.html')) {
  verifyAuth();
  fetchDashboard();
  loadTasks();
  loadErrorLogs();
}
