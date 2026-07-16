import React from 'react';
import ReactDOM from 'react-dom/client';

const App = () => {
  const [message, setMessage] = React.useState('');
  const [result, setResult] = React.useState('');

  const chat = async () => {
    const result = await fetch('http://localhost:8000/chat', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ message })
    }).then((r) => r.json());
    setResult(JSON.stringify(result, null, 2));
  };

  return (
    <div style={{ fontFamily: 'Arial', padding: 24, maxWidth: 900, margin: '0 auto' }}>
      <h1>Customer Support Assistant</h1>
      <textarea value={message} onChange={(e) => setMessage(e.target.value)} rows={6} style={{ width: '100%' }} placeholder="Describe the customer issue" />
      <button onClick={chat} style={{ marginTop: 12, padding: '10px 16px' }}>Analyze</button>
      <pre style={{ background: '#f5f5f5', padding: 12, marginTop: 16 }}>{result || 'Response will appear here.'}</pre>
    </div>
  );
};

ReactDOM.createRoot(document.getElementById('root')).render(<App />);
