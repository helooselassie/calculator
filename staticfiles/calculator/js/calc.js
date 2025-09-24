document.getElementById('calc-form').addEventListener('submit', async (e) => {
  e.preventDefault();

  const expr = document.getElementById('expression-field').value;
  const calcType = document.querySelector('input[name="calculator_type"]:checked')?.value || 'basic';
  if (!expr.trim()) return;

  const csrftoken = getCookie('csrftoken');
  const resp = await fetch('/api/evaluate/', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'X-CSRFToken': csrftoken
    },
    body: JSON.stringify({ expression: expr, calculator_type: calcType })
  });

  const data = await resp.json();
  const resultBox = document.getElementById('result-box');

  if (data.ok) {
    resultBox.textContent = 'Result: ' + data.result;
    resultBox.style.display = 'block';
    resultBox.className = "alert alert-success text-center mt-4";
    // Optionally: append to history dynamically instead of reloading
    // location.reload();
  } else {
    resultBox.textContent = 'Error: ' + data.error;
    resultBox.style.display = 'block';
    resultBox.className = "alert alert-danger text-center mt-4";
  }
});
