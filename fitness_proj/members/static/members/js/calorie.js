function calculateClientSide() {
  const age = parseFloat(document.getElementById('age').value);
  const gender = document.getElementById('gender').value;
  const h = parseFloat(document.getElementById('height_cm').value);
  const w = parseFloat(document.getElementById('weight_kg').value);
  const activity = document.getElementById('activity_level').value;

  if (!age || !h || !w) {
    alert('Please fill age, height, weight');
    return;
  }

  let bmr = 10 * w + 6.25 * h - 5 * age + (gender === 'M' ? 5 : -161);
  const mult = {
    'sedentary': 1.2,
    'light': 1.375,
    'moderate': 1.55,
    'very': 1.725,
    'extra': 1.9
  }[activity] || 1.2;

  const tdee = bmr * mult;
  const target = Math.max(1200, tdee - 500);

  const out = `
    <h4>Client-side result</h4>
    <ul>
      <li>BMR: ${bmr.toFixed(1)} kcal</li>
      <li>TDEE: ${tdee.toFixed(1)} kcal</li>
      <li>Suggested target (for loss): ${target.toFixed(1)} kcal</li>
    </ul>
  `;
  document.getElementById('client-result').innerHTML = out;
}
