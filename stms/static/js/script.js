// ✅ Handle Login Form Submit
const loginForm = document.getElementById("loginForm");
if (loginForm) {
  loginForm.addEventListener("submit", function (e) {
    // Let Django handle the form submission
    // Do not prevent default or redirect manually
  });
}

// ✅ Handle Register Form Submit
const registerForm = document.getElementById("registerForm");
if (registerForm) {
  registerForm.addEventListener("submit", function (e) {
    // Let Django handle the form submission
  });
}

// ✅ Create Task Form - Let Django Handle Submission
const createTaskForm = document.getElementById("createTaskForm");
if (createTaskForm) {
  createTaskForm.addEventListener("submit", function (e) {
    // Don't block submission, let Django handle it
  });
}

// ✅ Dashboard Search Filtering (if applicable for static/local preview only)
const taskList = document.getElementById("taskList");
const searchInput = document.getElementById("searchInput");

function loadTasks(filter = "") {
  if (taskList) {
    taskList.innerHTML = "";
    const tasks = JSON.parse(localStorage.getItem("tasks")) || [];
    tasks.forEach((task, index) => {
      if (task.title.toLowerCase().includes(filter.toLowerCase())) {
        const li = document.createElement("li");
        li.className = "task-item";
        li.innerHTML = `
          <div>
            <strong>${task.title}</strong><br/>
            <small>${task.desc}</small>
          </div>
          <div class="actions">
            <button class="edit" onclick="editTask(${index})">Edit</button>
            <button class="delete" onclick="deleteTask(${index})">Delete</button>
          </div>
        `;
        taskList.appendChild(li);
      }
    });
  }
}

if (searchInput) {
  searchInput.addEventListener("input", function () {
    loadTasks(this.value);
  });
}

// ✅ Delete Task (For localStorage prototype only)
function deleteTask(index) {
  const tasks = JSON.parse(localStorage.getItem("tasks")) || [];
  tasks.splice(index, 1);
  localStorage.setItem("tasks", JSON.stringify(tasks));
  window.location.reload();
}

// ✅ Edit Task (Prototype only)
function editTask(index) {
  localStorage.setItem("editTaskIndex", index);
  window.location.href = "edit-task.html";
}

// ✅ Edit Task - Form Handling
const editTaskForm = document.getElementById("editTaskForm");
if (editTaskForm) {
  editTaskForm.addEventListener("submit", function (e) {
    e.preventDefault();
    const index = localStorage.getItem("editTaskIndex");
    const tasks = JSON.parse(localStorage.getItem("tasks")) || [];
    tasks[index].title = document.getElementById("editTaskTitle").value;
    tasks[index].desc = document.getElementById("editTaskDesc").value;
    localStorage.setItem("tasks", JSON.stringify(tasks));
    localStorage.removeItem("editTaskIndex");
    alert("Task Updated!");
    window.location.href = "dashboard.html";
  });
}

const editTaskTitle = document.getElementById("editTaskTitle");
const editTaskDesc = document.getElementById("editTaskDesc");
if (editTaskTitle && editTaskDesc) {
  const index = localStorage.getItem("editTaskIndex");
  const tasks = JSON.parse(localStorage.getItem("tasks")) || [];
  if (tasks[index]) {
    editTaskTitle.value = tasks[index].title;
    editTaskDesc.value = tasks[index].desc;
  }
}

// ✅ Toggle Sidebar Menu (for mobile responsiveness)
const menuToggle = document.getElementById("menu-toggle");
const navLinks = document.getElementById("nav-links");
if (menuToggle && navLinks) {
  menuToggle.addEventListener("click", () => {
    navLinks.classList.toggle("show");
  });
}

// ✅ Load Section Dynamically (Optional JS-driven UI only)
function loadSection(section) {
  const main = document.getElementById("mainContent");
  if (!main) return;

  if (section === "overview") {
    main.innerHTML = `<h1>Dashboard Overview</h1><p>Here is a summary of your tasks and projects.</p>`;
  } else if (section === "addTask") {
    main.innerHTML = `
      <h1>Add New Task</h1>
      <form>
        <input type="text" placeholder="Task Name" required />
        <br /><br />
        <textarea placeholder="Task Details" required></textarea>
        <br /><br />
        <button type="submit">Add Task</button>
      </form>`;
  } else if (section === "calendar") {
    main.innerHTML = `<h1>Calendar View</h1><p>Coming soon: calendar integration.</p>`;
  } else if (section === "reports") {
    main.innerHTML = `<h1>Reports</h1><p>Visualize performance here.</p>`;
  }
}
