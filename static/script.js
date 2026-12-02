
const API_URL = "/api/tasks";

let tasks = [];
let currentFilter = "all";
let editingTaskId = null;

const taskList = document.getElementById("taskList");
const taskModal = document.getElementById("taskModal");
const taskForm = document.getElementById("taskForm");
const taskTitle = document.getElementById("taskTitle");
const taskDescription = document.getElementById("taskDescription");

document.getElementById("currentDate").textContent =
    new Date().toLocaleDateString("id-ID", {
        weekday: "long",
        day: "numeric",
        month: "long",
        year: "numeric"
    });

// Memanggil API
async function apiRequest(url, options = {}) {
    try {
        const response = await fetch(url, options);

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.message || "Permintaan gagal");
        }

        return result;

    } catch (error) {
        alert(error.message || "Tidak dapat terhubung ke server");
        throw error;
    }
}

// Mengambil semua tugas
async function loadTasks() {
    try {
        const result = await apiRequest(API_URL);

        tasks = result.data;
        renderTasks();

    } catch (error) {
        taskList.innerHTML =
            '<p class="empty-state">Gagal memuat tugas. Coba muat ulang halaman.</p>';
    }
}

// Menampilkan tugas
function renderTasks() {
    document.getElementById("totalTasks").textContent = tasks.length;

    const completed = tasks.filter(task => task.is_completed).length;
    const pending = tasks.length - completed;

    document.getElementById("completedTasks").textContent = completed;
    document.getElementById("pendingTasks").textContent = pending;

    let filteredTasks = tasks;

    if (currentFilter === "pending") {
        filteredTasks = tasks.filter(task => !task.is_completed);
    } else if (currentFilter === "completed") {
        filteredTasks = tasks.filter(task => task.is_completed);
    }

    taskList.innerHTML = "";

    if (filteredTasks.length === 0) {
        taskList.innerHTML =
            '<div class="empty-state">Belum ada tugas di sini. Yuk, tambahkan tugas baru! ✨</div>';
        return;
    }

    filteredTasks.forEach(task => {
        const card = document.createElement("div");

        card.className = "task-card" +
            (task.is_completed ? " completed" : "");

        const checkbox = document.createElement("input");
        checkbox.type = "checkbox";
        checkbox.className = "task-check";
        checkbox.checked = task.is_completed;
        checkbox.setAttribute("aria-label", "Tandai tugas selesai");

        checkbox.addEventListener("change", () => {
            toggleTask(task.id, checkbox.checked);
        });

        const info = document.createElement("div");
        info.className = "task-info";

        const title = document.createElement("h3");
        title.textContent = task.title;

        const description = document.createElement("p");
        description.textContent = task.description || "Tidak ada deskripsi";

        info.append(title, description);

        const actions = document.createElement("div");
        actions.className = "task-actions";

        const editButton = document.createElement("button");
        editButton.className = "action-btn";
        editButton.textContent = "Edit";
        editButton.addEventListener("click", () => {
            openEditModal(task);
        });

        const deleteButton = document.createElement("button");
        deleteButton.className = "action-btn delete-btn";
        deleteButton.textContent = "Hapus";
        deleteButton.addEventListener("click", () => {
            deleteTask(task.id);
        });

        actions.append(editButton, deleteButton);
        card.append(checkbox, info, actions);

        taskList.appendChild(card);
    });
}

// Membuka modal tambah
document.getElementById("openModal").addEventListener("click", () => {
    editingTaskId = null;
    taskForm.reset();
    document.getElementById("modalTitle").textContent = "Tambah Tugas Baru";
    taskModal.classList.add("show");
});

// Menutup modal
function closeModal() {
    taskModal.classList.remove("show");
    editingTaskId = null;
    taskForm.reset();
}

document.getElementById("closeModal").addEventListener("click", closeModal);

taskModal.addEventListener("click", event => {
    if (event.target === taskModal) {
        closeModal();
    }
});

// Menambahkan atau mengedit tugas
taskForm.addEventListener("submit", async event => {
    event.preventDefault();

    const title = taskTitle.value.trim();
    const description = taskDescription.value.trim();

    if (!title) {
        alert("Nama tugas wajib diisi!");
        return;
    }

    const isEditing = editingTaskId !== null;

    const url = isEditing
        ? `${API_URL}/${editingTaskId}`
        : API_URL;

    const method = isEditing ? "PUT" : "POST";

    try {
        await apiRequest(url, {
            method: method,
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                title: title,
                description: description
            })
        });

        alert(isEditing
            ? "Tugas berhasil diperbarui!"
            : "Tugas berhasil ditambahkan!");

        closeModal();
        await loadTasks();

    } catch (error) {
        console.error(error);
    }
});

// Membuka modal edit
function openEditModal(task) {
    editingTaskId = task.id;

    taskTitle.value = task.title;
    taskDescription.value = task.description;

    document.getElementById("modalTitle").textContent = "Edit Tugas";

    taskModal.classList.add("show");
}

// Mengubah status tugas
async function toggleTask(id, status) {
    try {
        await apiRequest(`${API_URL}/${id}/complete`, {
            method: "PATCH",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                is_completed: status
            })
        });

        await loadTasks();

    } catch (error) {
        await loadTasks();
    }
}

// Menghapus tugas
async function deleteTask(id) {
    const confirmation = confirm("Apakah kamu yakin ingin menghapus tugas ini?");

    if (!confirmation) return;

    try {
        await apiRequest(`${API_URL}/${id}`, {
            method: "DELETE"
        });

        alert("Tugas berhasil dihapus!");

        await loadTasks();

    } catch (error) {
        console.error(error);
    }
}

// Filter tugas
document.querySelectorAll(".filter-btn").forEach(button => {
    button.addEventListener("click", () => {
        document.querySelectorAll(".filter-btn").forEach(btn => {
            btn.classList.remove("active");
        });

        button.classList.add("active");
        currentFilter = button.dataset.filter;

        renderTasks();
    });
});

// Menjalankan aplikasi
loadTasks();
