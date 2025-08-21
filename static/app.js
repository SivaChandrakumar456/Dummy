(() => {
  const messagesEl = document.getElementById('messages');
  const formEl = document.getElementById('chat-form');
  const inputEl = document.getElementById('message-input');
  const sendBtn = document.getElementById('send-btn');

  /**
   * Client-side message history, sent to the server on every request.
   * Each entry: { role: 'user'|'assistant'|'system', content: string }
   */
  const history = [];

  function appendMessage(role, content) {
    const wrapper = document.createElement('div');
    wrapper.className = `message ${role}`;
    const bubble = document.createElement('div');
    bubble.className = 'bubble';
    bubble.textContent = content;
    wrapper.appendChild(bubble);
    messagesEl.appendChild(wrapper);
    messagesEl.scrollTop = messagesEl.scrollHeight;
  }

  async function sendMessage(text) {
    if (!text.trim()) return;

    // Optimistically render user message
    history.push({ role: 'user', content: text });
    appendMessage('user', text);
    inputEl.value = '';
    inputEl.focus();

    try {
      sendBtn.disabled = true;
      const resp = await fetch('/api/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message: text, history })
      });
      const data = await resp.json();
      const reply = data.reply || data.error || 'No response';
      history.push({ role: 'assistant', content: reply });
      appendMessage('assistant', reply);
    } catch (err) {
      const msg = 'Network error. Please try again.';
      history.push({ role: 'assistant', content: msg });
      appendMessage('assistant', msg);
    } finally {
      sendBtn.disabled = false;
    }
  }

  formEl.addEventListener('submit', (e) => {
    e.preventDefault();
    const text = inputEl.value;
    sendMessage(text);
  });
})();

