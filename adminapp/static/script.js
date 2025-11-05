// Sample data store
let users = [
    { id: 1, name: 'John Doe', email: 'john@example.com', status: 'Active' },
    { id: 2, name: 'Jane Smith', email: 'jane@example.com', status: 'Pending' }
];

// Initialize dashboard
document.addEventListener('DOMContentLoaded', () => {
    // Card animation
    const cards = document.querySelectorAll('.card');
    cards.forEach((card, index) => {
        card.style.opacity = '0';
        card.style.transform = 'translateY(20px)';
        setTimeout(() => {
            card.style.transition = 'opacity 0.5s ease, transform 0.5s ease';
            card.style.opacity = '1';
            card.style.transform = 'translateY(0)';
        }, index * 100);
    });

    // Sidebar navigation
    const navLinks = document.querySelectorAll('.nav-link');
    const sections = document.querySelectorAll('.section');
    const pageTitle = document.getElementById('page-title');

    navLinks.forEach(link => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            const sectionId = link.getAttribute('data-section');
            navLinks.forEach(l => l.classList.remove('active'));
            link.classList.add('active');

            sections.forEach(section => section.classList.add('d-none'));
            document.getElementById(`${sectionId}-section`).classList.remove('d-none');
            pageTitle.textContent = sectionId.charAt(0).toUpperCase() + sectionId.slice(1);
        });
    });

    // Dropdown actions
    const dropdownItems = document.querySelectorAll('.dropdown-item');
    dropdownItems.forEach(item => {
        item.addEventListener('click', (e) => {
            e.preventDefault();
            const action = item.getAttribute('data-action');
            if (action === 'logout') {
                alert('Logging out...');
                // Implement actual logout logic here
            } else {
                alert(`${action.charAt(0).toUpperCase() + action.slice(1)} page would open here.`);
            }
        });
    });

    // User table actions
    const userTable = document.getElementById('user-table');
    const editUserModal = new bootstrap.Modal(document.getElementById('editUserModal'));
    const editUserForm = document.getElementById('edit-user-form');
    const saveUserBtn = document.getElementById('save-user');

    userTable.addEventListener('click', (e) => {
        const target = e.target.closest('button');
        if (!target) return;

        const row = target.closest('tr');
        const userId = parseInt(row.getAttribute('data-id'));

        if (target.classList.contains('edit-user')) {
            const user = users.find(u => u.id === userId);
            document.getElementById('user-id').value = user.id;
            document.getElementById('user-name').value = user.name;
            document.getElementById('user-email').value = user.email;
            document.getElementById('user-status').value = user.status;
            editUserModal.show();
        } else if (target.classList.contains('delete-user')) {
            if (confirm(`Are you sure you want to delete user ID ${userId}?`)) {
                users = users.filter(u => u.id !== userId);
                updateUserTable();
                updateStats();
            }
        }
    });

    // Save user changes
    saveUserBtn.addEventListener('click', () => {
        const userId = parseInt(document.getElementById('user-id').value);
        const name = document.getElementById('user-name').value;
        const email = document.getElementById('user-email').value;
        const status = document.getElementById('user-status').value;

        if (!name || !email) {
            alert('Please fill in all fields.');
            return;
        }

        const userIndex = users.findIndex(u => u.id === userId);
        if (userIndex !== -1) {
            users[userIndex] = { id: userId, name, email, status };
        } else {
            const newId = users.length ? Math.max(...users.map(u => u.id)) + 1 : 1;
            users.push({ id: newId, name, email, status });
        }

        updateUserTable();
        updateStats();
        editUserModal.hide();
        editUserForm.reset();
    });

    // Update user table
    function updateUserTable() {
        const tbody = userTable.querySelector('tbody');
        tbody.innerHTML = '';
        users.forEach(user => {
            const row = document.createElement('tr');
            row.setAttribute('data-id', user.id);
            row.innerHTML = `
                <td>${user.id}</td>
                <td>${user.name}</td>
                <td>${user.email}</td>
                <td><span class="badge bg-${user.status === 'Active' ? 'success' : user.status === 'Pending' ? 'warning' : 'secondary'}">${user.status}</span></td>
                <td>
                    <button class="btn btn-sm btn-primary edit-user"><i class="fas fa-edit"></i></button>
                    <button class="btn btn-sm btn-danger delete-user"><i class="fas fa-trash"></i></button>
                </td>
            `;
            tbody.appendChild(row);
        });
    }

    // Update dashboard stats
    function updateStats() {
        document.getElementById('total-users').textContent = users.length;
        // Placeholder for revenue and sessions calculations
        document.getElementById('revenue').textContent = `$${Math.floor(Math.random() * 10000 + 10000)}`;
        document.getElementById('sessions').textContent = Math.floor(users.length * (Math.random() * 50 + 100));
    }
});