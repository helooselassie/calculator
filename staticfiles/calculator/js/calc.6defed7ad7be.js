function getCookie(name) {
  // simple cookie getter for csrftoken
  const match = document.cookie.match('(^|;)\\s*' + name + '\\s*=\\s*([^;]+)');
  return match ? match.pop() : '';
}

document.getElementById('calc-form').addEventListener('submit', async (e) => {
  e.preventDefault();
  const expr = document.getElementById('expr').value;
  if (!expr.trim()) return;
  const csrftoken = getCookie('csrftoken');

  const resp = await fetch('/api/evaluate/', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'X-CSRFToken': csrftoken
    },
    body: JSON.stringify({ expression: expr })
  });

  const data = await resp.json();
  if (data.ok) {
    document.getElementById('result').textContent = 'Result: ' + data.result;
    // Optionally reload or append to history
    location.reload(); // easiest: reload to get updated history
  } else {
    document.getElementById('result').textContent = 'Error: ' + data.error;
  }
});
