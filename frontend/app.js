const apiBase = 'http://localhost:8000';

async function checkHealth() {
  try {
    const res = await fetch(`${apiBase}/health`);
    const data = await res.json();
    document.getElementById('status').textContent = JSON.stringify(data, null, 2);
  } catch (err) {
    document.getElementById('status').textContent = 'Error: ' + err.message;
  }
}

document.getElementById('healthBtn').addEventListener('click', checkHealth);
