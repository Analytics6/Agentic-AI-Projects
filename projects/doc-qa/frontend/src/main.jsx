import React from 'react';
import ReactDOM from 'react-dom/client';

const App = () => {
  const [question, setQuestion] = React.useState('');
  const [response, setResponse] = React.useState('');

  const ask = async () => {
    const result = await fetch('http://localhost:8000/ask', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ question })
    }).then((r) => r.json());
    setResponse(result.answer);
  };

  return (
    <div style={{ fontFamily: 'Arial', padding: 24, maxWidth: 900, margin: '0 auto' }}>
      <h1>Enterprise Document Q&A</h1>
      <textarea value={question} onChange={(e) => setQuestion(e.target.value)} rows={6} style={{ width: '100%' }} placeholder="Ask a question about your uploaded knowledge base" />
      <button onClick={ask} style={{ marginTop: 12, padding: '10px 16px' }}>Ask</button>
      <pre style={{ background: '#f5f5f5', padding: 12, marginTop: 16 }}>{response || 'Response will appear here.'}</pre>
    </div>
  );
};

ReactDOM.createRoot(document.getElementById('root')).render(<App />);
