const promptInput = document.getElementById('textPrompt');
const generateBtn = document.getElementById('generateBtn');
const status = document.getElementById('status');
const resultImage = document.getElementById('resultImage');

generateBtn.addEventListener('click', async () => {
  const prompt = promptInput.value.trim();
  if (!prompt) {
    alert('Enter a prompt.');
    return;
  }

  status.textContent = 'Status: generating (backend)...';
  resultImage.src = '';

  try {
    const res = await fetch('/generate', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ prompt }),
    });

    if (!res.ok) {
      const text = await res.text();
      throw new Error(`Status ${res.status}: ${text}`);
    }

    const json = await res.json();
    if (json.image && json.image.startsWith('data:image')) {
      resultImage.src = json.image;
      status.textContent = 'Status: done. Backend image shown below.';
    } else {
      status.textContent = 'Status: backend did not return image. See console.';
      console.error('Backend response', json);
    }
  } catch (error) {
    status.textContent = 'Status: error';
    console.error(error);
    alert('Image generation failed. Check server logs. ' + error.message);
  }
});
