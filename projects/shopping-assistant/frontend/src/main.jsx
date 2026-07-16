import React from 'react';
import ReactDOM from 'react-dom/client';

const App = () => {
  const [request, setRequest] = React.useState('');
  const [result, setResult] = React.useState('');

  const recommend = async () => {
    const result = await fetch('http://localhost:8000/recommend', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ user_request: request })
    }).then((r) => r.json());
    setResult(JSON.stringify(result, null, 2));
  };

  return (
    <div style={{ fontFamily: 'Arial', padding: 24, maxWidth: 900, margin: '0 auto' }}>
      <h1>Shopping Assistant</h1>
      <textarea value={request} onChange={(e) => setRequest(e.target.value)} rows={6} style={{ width: '100%' }} placeholder="Describe the product you want" />
      <button onClick={recommend} style={{ marginTop: 12, padding: '10px 16px' }}>Recommend</button>
      <pre style={{ background: '#f5f5f5', padding: 12, marginTop: 16 }}>{result || 'Recommendations will appear here.'}</pre>
    </div>
  );
};

ReactDOM.createRoot(document.getElementById('root')).render(<App />);
