import React from 'react';
import ReactDOM from 'react-dom/client';

const App = () => {
  const [resume, setResume] = React.useState('');
  const [jobDescription, setJobDescription] = React.useState('');
  const [result, setResult] = React.useState('');

  const runMatch = async () => {
    const result = await fetch('http://localhost:8000/match', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ resume_text: resume, job_description: jobDescription })
    }).then((r) => r.json());
    setResult(JSON.stringify(result, null, 2));
  };

  return (
    <div style={{ fontFamily: 'Arial', padding: 24, maxWidth: 900, margin: '0 auto' }}>
      <h1>Resume Matcher</h1>
      <textarea value={resume} onChange={(e) => setResume(e.target.value)} rows={6} style={{ width: '100%', marginBottom: 12 }} placeholder="Paste resume" />
      <textarea value={jobDescription} onChange={(e) => setJobDescription(e.target.value)} rows={6} style={{ width: '100%' }} placeholder="Paste job description" />
      <button onClick={runMatch} style={{ marginTop: 12, padding: '10px 16px' }}>Match</button>
      <pre style={{ background: '#f5f5f5', padding: 12, marginTop: 16 }}>{result || 'Results will appear here.'}</pre>
    </div>
  );
};

ReactDOM.createRoot(document.getElementById('root')).render(<App />);
