document.addEventListener('DOMContentLoaded', function() {
  // ========== DOM Elements ==========
  const sidebar = document.querySelector('.sidebar');
  const navLinks = document.querySelectorAll('.nav-links a');
  const cards = document.querySelectorAll('.card');
  const taskRows = document.querySelectorAll('.task-list tbody tr');
  const teamItems = document.querySelectorAll('.team-list li');
  
  // ========== Sidebar Toggle (for mobile) ==========
  const sidebarToggle = document.createElement('div');
  sidebarToggle.className = 'sidebar-toggle';
  sidebarToggle.innerHTML = '<i class="fas fa-bars"></i>';
  document.body.appendChild(sidebarToggle);
  
  sidebarToggle.addEventListener('click', function() {
    sidebar.classList.toggle('active');
    sidebarToggle.classList.toggle('active');
  });

  // ========== Navigation Active State ==========
  navLinks.forEach(link => {
    link.addEventListener('click', function(e) {
      navLinks.forEach(l => l.classList.remove('active'));
      this.classList.add('active');
      
      // Smooth scroll to section if it exists on same page
      const targetId = this.getAttribute('href');
      if (targetId.startsWith('#')) {
        e.preventDefault();
        const targetSection = document.querySelector(targetId);
        if (targetSection) {
          window.scrollTo({
            top: targetSection.offsetTop - 20,
            behavior: 'smooth'
          });
        }
      }
    });
  });

  // ========== Card Animation ==========
  cards.forEach(card => {
    card.addEventListener('mouseenter', function() {
      this.style.transform = 'translateY(-5px)';
    });
    
    card.addEventListener('mouseleave', function() {
      this.style.transform = 'translateY(0)';
    });
  });

  // ========== Task Row Interaction ==========
  taskRows.forEach(row => {
    row.addEventListener('click', function(e) {
      // Don't trigger if clicking on action links
      if (!e.target.closest('a, button')) {
        this.classList.toggle('expanded');
      }
    });
  });

  // ========== Team Item Interaction ==========
  teamItems.forEach(item => {
    item.addEventListener('click', function() {
      this.classList.toggle('selected');
    });
  });

  // ========== Charts Configuration ==========
  // Monthly Task Chart
  const monthlyCtx = document.getElementById('monthlyTaskChart');
  if (monthlyCtx) {
    new Chart(monthlyCtx, {
      type: 'bar',
      data: {
        labels: JSON.parse(monthlyCtx.dataset.labels || '[]'),
        datasets: [{
          label: 'Tasks Created',
          data: JSON.parse(monthlyCtx.dataset.counts || '[]'),
          backgroundColor: 'rgba(75, 192, 192, 0.6)',
          borderColor: 'rgba(75, 192, 192, 1)',
          borderWidth: 1,
          barThickness: 40
        }]
      },
      options: {
        responsive: true,
        scales: {
          y: {
            beginAtZero: true,
            ticks: {
              precision: 0
            }
          }
        },
        animation: {
          duration: 1500,
          easing: 'easeOutQuart'
        }
      }
    });
  }

  // Task Status Chart
  const statusCtx = document.getElementById('taskStatusChart');
  if (statusCtx) {
    new Chart(statusCtx, {
      type: 'doughnut',
      data: {
        labels: ['Pending', 'Completed'],
        datasets: [{
          data: [
            statusCtx.dataset.pending || 0, 
            statusCtx.dataset.completed || 0
          ],
          backgroundColor: [
            'rgba(255, 159, 64, 0.7)',
            'rgba(54, 162, 235, 0.7)'
          ],
          borderColor: [
            'rgba(255, 159, 64, 1)',
            'rgba(54, 162, 235, 1)'
          ],
          borderWidth: 2
        }]
      },
      options: {
        responsive: true,
        plugins: {
          legend: {
            position: 'bottom',
            labels: {
              font: {
                size: 14
              }
            }
          },
          tooltip: {
            callbacks: {
              label: function(context) {
                const total = context.dataset.data.reduce((a, b) => a + b, 0);
                const value = context.raw;
                const percentage = Math.round((value / total) * 100);
                return `${context.label}: ${value} (${percentage}%)`;
              }
            }
          }
        },
        animation: {
          animateScale: true,
          animateRotate: true
        }
      }
    });
  }

  // ========== Notification System ==========
  function showNotification(message, type = 'info') {
    const notification = document.createElement('div');
    notification.className = `notification ${type}`;
    notification.innerHTML = `
      <span>${message}</span>
      <button class="close-btn"><i class="fas fa-times"></i></button>
    `;
    document.body.appendChild(notification);
    
    setTimeout(() => {
      notification.classList.add('show');
    }, 100);
    
    notification.querySelector('.close-btn').addEventListener('click', function() {
      notification.classList.remove('show');
      setTimeout(() => {
        notification.remove();
      }, 300);
    });
    
    setTimeout(() => {
      notification.classList.remove('show');
      setTimeout(() => {
        notification.remove();
      }, 300);
    }, 5000);
  }

  // Example notification (you can trigger this from your Django backend)
  // showNotification('Dashboard loaded successfully!', 'success');

  // ========== Dynamic Data Loading ==========
  function refreshTaskData() {
    fetch('/api/task-stats/')
      .then(response => response.json())
      .then(data => {
        document.querySelector('.task-card p').textContent = data.total_tasks;
        document.querySelector('.pending-card p').textContent = data.pending_tasks;
        document.querySelector('.completed-card p').textContent = data.completed_tasks;
        
        // Add animation to updated numbers
        const counters = document.querySelectorAll('.card p');
        counters.forEach(counter => {
          counter.classList.add('updated');
          setTimeout(() => {
            counter.classList.remove('updated');
          }, 1000);
        });
      });
  }

  // Auto-refresh every 60 seconds
  // setInterval(refreshTaskData, 60000);
});

// ========== Add CSS for JS-created elements ==========
const dynamicStyles = document.createElement('style');
dynamicStyles.textContent = `
  /* Sidebar Toggle */
  .sidebar-toggle {
    display: none;
    position: fixed;
    top: 20px;
    left: 20px;
    background: #4f46e5;
    color: white;
    width: 40px;
    height: 40px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    cursor: pointer;
    z-index: 1000;
    box-shadow: 0 2px 10px rgba(0,0,0,0.2);
    transition: all 0.3s ease;
  }
  
  .sidebar-toggle:hover {
    transform: scale(1.1);
  }
  
  .sidebar-toggle.active {
    left: 260px;
  }
  
  /* Expanded Task Row */
  .task-list tr.expanded {
    background: #f8f9fa;
    box-shadow: inset 0 0 0 2px #4f46e5;
  }
  
  /* Selected Team Item */
  .team-list li.selected {
    background: rgba(79, 70, 229, 0.1);
    border-left: 3px solid #4f46e5;
  }
  
  /* Notification System */
  .notification {
    position: fixed;
    bottom: 20px;
    right: 20px;
    padding: 15px 20px;
    border-radius: 8px;
    color: white;
    display: flex;
    align-items: center;
    justify-content: space-between;
    max-width: 300px;
    transform: translateX(150%);
    transition: transform 0.3s ease;
    z-index: 1000;
  }
  
  .notification.show {
    transform: translateX(0);
  }
  
  .notification.info {
    background: #4f46e5;
  }
  
  .notification.success {
    background: #10b981;
  }
  
  .notification.error {
    background: #ef4444;
  }
  
  .notification .close-btn {
    background: transparent;
    border: none;
    color: white;
    margin-left: 15px;
    cursor: pointer;
  }
  
  /* Counter Animation */
  .card p.updated {
    animation: pulse 0.5s ease;
  }
  
  @keyframes pulse {
    0% { transform: scale(1); }
    50% { transform: scale(1.1); }
    100% { transform: scale(1); }
  }
  
  @media (max-width: 768px) {
    .sidebar {
      transform: translateX(-100%);
      position: fixed;
      z-index: 999;
      height: 100vh;
    }
    
    .sidebar.active {
      transform: translateX(0);
    }
    
    .sidebar-toggle {
      display: flex;
    }
  }
`;
document.head.appendChild(dynamicStyles);