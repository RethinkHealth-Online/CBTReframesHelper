document.getElementById('analyze').addEventListener('click', async () => {
  const thought = document.getElementById('thought').value.trim();
  if (!thought) return alert('Please enter a thought');
  const res = await fetch('/analyze', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ text: thought })
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({}));
    return alert(err.error || 'Analysis failed');
  }
  const data = await res.json();
  const stylesEl = document.getElementById('styles');
  const reframesEl = document.getElementById('reframes');
  stylesEl.innerHTML = '';
  reframesEl.innerHTML = '';
  data.styles.forEach(s => {
    const li = document.createElement('li');
    li.textContent = `${s.label} — ${s.description}`;
    stylesEl.appendChild(li);
  });
  data.reframes.forEach(r => {
    const li = document.createElement('li');
    li.textContent = r;
    reframesEl.appendChild(li);
  });
  
  // Display support message if available
  if (data.support) {
    const supportEl = document.getElementById('support');
    if (!supportEl) {
      const newSupportEl = document.createElement('div');
      newSupportEl.id = 'support';
      newSupportEl.className = 'support-message';
      reframesEl.parentNode.insertBefore(newSupportEl, reframesEl.nextSibling);
    }
    document.getElementById('support').innerHTML = '<p><em>' + data.support + '</em></p>';
  }
  
  // Update LLM status and raw response
  const llmStatus = document.getElementById('llm-status');
  const llmDetails = document.getElementById('llm-details');
  
  let statusMsg = '';
  if (data.llm_used_for_styles && data.llm_used_for_reframes) {
    statusMsg = '✅ OpenAI LLM used for both style detection and reframe generation';
  } else if (data.llm_used_for_styles) {
    statusMsg = '✅ OpenAI LLM used for style detection (rule-based reframes)';
  } else if (data.llm_used_for_reframes) {
    statusMsg = '✅ OpenAI LLM used for reframe generation (rule-based style detection)';
  } else if (data.llm_used) {
    statusMsg = '✅ OpenAI LLM was used';
  } else {
    statusMsg = '⚠️ OpenAI API not configured—using rule-based analysis instead';
  }
  
  llmStatus.textContent = statusMsg;
  
  if (data.llm_used || data.llm_raw_styles || data.llm_raw_reframes) {
    let rawContent = '';
    if (data.llm_raw_styles) {
      rawContent += '<h4>Style Detection Raw API Output:</h4>\n<pre>' + JSON.stringify(data.llm_raw_styles, null, 2) + '</pre>\n';
    }
    if (data.llm_raw_reframes) {
      rawContent += '<h4>Reframe Generation Raw API Output:</h4>\n<pre>' + JSON.stringify(data.llm_raw_reframes, null, 2) + '</pre>';
    }
    llmDetails.innerHTML = rawContent;
  } else {
    llmDetails.innerHTML = '<p>To enable AI-powered analysis, set your OPENAI_API_KEY environment variable and restart the server.</p>';
  }
  
  document.getElementById('results').classList.remove('hidden');
});

