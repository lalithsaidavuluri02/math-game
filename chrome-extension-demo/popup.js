const messageEl = document.getElementById('message');
const button = document.getElementById('show-message');

button.addEventListener('click', () => {
  const tips = [
    'Practice multiplication tables in order.',
    'Use mental grouping for faster addition.',
    'Check your answer by reversing the operation.',
    'Focus on one step at a time.',
  ];
  const tip = tips[Math.floor(Math.random() * tips.length)];
  messageEl.textContent = tip;
});
