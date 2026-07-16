import React from 'react';
import ReactDOM from 'react-dom/client';

const App = () => {
  const [transcript, setTranscript] = React.useState('');
  const [result, setResult] = React.useState('');

  const summarize = async () => {
    const result = await fetch('http://localhost:8000/summarize', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ transcript })
    }).then((r) => r.json());
    setResult(JSON.stringify(result, null, 2));
  };

  return (
    <div style={{ fontFamily: 'Arial', padding: 24, maxWidth: 900, margin: '0 auto' }}>
      <h1>Meeting Summarizer</h1>
      <textarea value={transcript} onChange={(e) => setTranscript(e.target.value)} rows={8} style={{ width: '100%' }} placeholder="Paste meeting transcript" />
      <button onClick={summarize} style={{ marginTop: 12, padding: '10px 16px' }}>Summarize</button>
      <pre style={{ background: '#f5f5f5', padding: 12, marginTop: 16 }}>{result || 'Summary will appear here.'}</pre>
    </div>
  );
};

ReactDOM.createRoot(document.getElementById('root')).render(<App />);
