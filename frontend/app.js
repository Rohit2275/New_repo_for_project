const API_BASE_URL = "http://127.0.0.1:8000";

async function loadEmployees() {
  const status = document.getElementById("status");
  const list = document.getElementById("employee-list");
  const count = document.getElementById("employee-count");
  status.textContent = "Loading employees…";
  list.innerHTML = "";

  try {
    const response = await fetch(`${API_BASE_URL}/employees`);
    if (!response.ok) throw new Error(`API returned HTTP ${response.status}`);
    const employees = await response.json();
    count.textContent = `${employees.length} employee(s)`;

    if (employees.length === 0) {
      list.innerHTML = "<tr><td colspan='3'>No employees found.</td></tr>";
    } else {
      for (const employee of employees) {
        const row = document.createElement("tr");
        for (const value of [employee.id, employee.name, employee.department]) {
          const cell = document.createElement("td");
          cell.textContent = value;
          row.appendChild(cell);
        }
        list.appendChild(row);
      }
    }
    status.textContent = "Employee data loaded successfully.";
  } catch (error) {
    count.textContent = "Unavailable";
    list.innerHTML = "<tr><td colspan='3'>Could not load employee data.</td></tr>";
    status.textContent = `API connection failed: ${error.message}`;
  }
}
document.getElementById("refresh-btn").addEventListener("click", loadEmployees);
loadEmployees();
