import { useEffect, useRef, useState } from "react";

const API_BASE = "/api";

async function request(path, options = {}) {
  const response = await fetch(`${API_BASE}${path}`, options);
  if (!response.ok) {
    const body = await response.json().catch(() => ({}));
    throw new Error(body.detail || `Request failed (${response.status}).`);
  }
  return response;
}

function Sources({ sources = [] }) {
  if (!sources.length) return null;
  return (
    <details className="sources">
      <summary>Sources ({sources.length})</summary>
      <ul>
        {sources.map((source) => (
          <li key={`${source.source}-${source.page}-${source.title}`}>
            <strong>{source.title}</strong>
            <span>
              {source.source}
              {source.page > 0 ? ` · page ${source.page}` : ""}
              {source.score !== undefined ? ` · relevance ${source.score}` : ""}
            </span>
          </li>
        ))}
      </ul>
    </details>
  );
}

export default function App() {
  const [token, setToken] = useState(() => localStorage.getItem("support_token") || "");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [messages, setMessages] = useState([]);
  const [question, setQuestion] = useState("");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const [progress, setProgress] = useState([]);
  const bottomRef = useRef(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages, progress]);

  useEffect(() => {
    if (!token) return;
    request("/chat/history", { headers: { Authorization: `Bearer ${token}` } })
      .then((response) => response.json())
      .then(({ messages: history }) => setMessages(history || []))
      .catch(() => {
        localStorage.removeItem("support_token");
        setToken("");
      });
  }, [token]);

  async function signIn(event) {
    event.preventDefault();
    setError("");
    try {
      const response = await request("/auth/login", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email, password }),
      });
      const data = await response.json();
      localStorage.setItem("support_token", data.access_token);
      setToken(data.access_token);
    } catch (issue) {
      setError(issue.message);
    }
  }

  async function sendMessage(event) {
    event.preventDefault();
    const text = question.trim();
    if (!text || busy) return;

    setQuestion("");
    setError("");
    setBusy(true);
    setProgress([]);
    setMessages((current) => [...current, { question: text, pending: true }]);

    try {
      const response = await request("/chat/stream", {
        method: "POST",
        headers: {
          Authorization: `Bearer ${token}`,
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ message: text }),
      });
      const reader = response.body.getReader();
      const decoder = new TextDecoder();
      let buffer = "";
      let finalAnswer;

      while (true) {
        const { value, done } = await reader.read();
        buffer += decoder.decode(value || new Uint8Array(), { stream: !done });
        const frames = buffer.split("\n\n");
        buffer = frames.pop() || "";

        for (const frame of frames) {
          const line = frame.split("\n").find((entry) => entry.startsWith("data: "));
          if (!line) continue;
          const event = JSON.parse(line.slice(6));
          if (event.type === "progress") {
            setProgress((current) => [...current, event.label]);
          } else if (event.type === "answer") {
            finalAnswer = event;
          } else if (event.type === "error") {
            throw new Error(event.detail || "The response could not be generated.");
          }
        }
        if (done) break;
      }

      if (!finalAnswer) throw new Error("The server ended the stream without an answer.");
      setMessages((current) => [
        ...current.slice(0, -1),
        {
          question: text,
          answer: finalAnswer.answer,
          intent: finalAnswer.intent,
          llm_mode: finalAnswer.llm_mode,
          sources: finalAnswer.sources || [],
        },
      ]);
    } catch (issue) {
      setMessages((current) => current.filter((message) => !message.pending));
      setError(issue.message);
    } finally {
      setBusy(false);
      setProgress([]);
    }
  }

  function signOut() {
    localStorage.removeItem("support_token");
    setToken("");
    setMessages([]);
    setError("");
  }

  if (!token) {
    return (
      <main className="login-page">
        <form className="login-card" onSubmit={signIn}>
          <p className="eyebrow">NORTHSTAR · CUSTOMER CARE</p>
          <h1>How can we help?</h1>
          <p className="muted">Sign in to chat with the retail support team.</p>
          <label>
            Email
            <input
              autoComplete="username"
              onChange={(event) => setEmail(event.target.value)}
              required
              type="email"
              value={email}
            />
          </label>
          <label>
            Password
            <input
              autoComplete="current-password"
              onChange={(event) => setPassword(event.target.value)}
              required
              type="password"
              value={password}
            />
          </label>
          {error && <p className="error">{error}</p>}
          <button className="primary" type="submit">Sign in</button>
          <p className="hint">Demo: demo@retail.test · Demo123!</p>
        </form>
      </main>
    );
  }

  return (
    <main className="app-shell">
      <header className="topbar">
        <a aria-label="Northstar home" className="brand" href="/">NORTHSTAR</a>
        <div>
          <span className="status-dot" /> Support workspace
        </div>
        <button className="quiet-button" onClick={signOut} type="button">Sign out</button>
      </header>

      <section aria-label="Support conversation" className="conversation">
        <div className="welcome">
          <p className="eyebrow">HERE TO HELP</p>
          <h1>Good day. What can we help with?</h1>
          <p className="muted">
            Ask about an order, a product, returns, rewards, or store policy.
          </p>
        </div>
        {messages.map((message, index) => (
          <article className="exchange" key={`${message.created_at || ""}-${index}`}>
            <div className="bubble customer">{message.question}</div>
            {message.answer ? (
              <div className="assistant-reply">
                <div className="bubble assistant">{message.answer}</div>
                <div className="answer-meta">
                  {message.intent && <span>{message.intent} specialist</span>}
                  {message.llm_mode && <span>{message.llm_mode}</span>}
                </div>
                <Sources sources={message.sources} />
              </div>
            ) : message.pending ? (
              <div className="bubble assistant pending">
                {progress.length ? progress.join(" → ") : "Preparing a response…"}
              </div>
            ) : null}
          </article>
        ))}
        <div ref={bottomRef} />
      </section>

      <footer className="composer-wrap">
        {error && <p className="error composer-error">{error}</p>}
        <form className="composer" onSubmit={sendMessage}>
          <textarea
            aria-label="Your message"
            disabled={busy}
            maxLength={2000}
            onChange={(event) => setQuestion(event.target.value)}
            onKeyDown={(event) => {
              if (event.key === "Enter" && !event.shiftKey) {
                event.preventDefault();
                event.currentTarget.form.requestSubmit();
              }
            }}
            placeholder="Write your message…"
            rows={1}
            value={question}
          />
          <button className="primary send-button" disabled={busy || !question.trim()} type="submit">
            {busy ? "…" : "Send"}
          </button>
        </form>
        <p className="hint">Please don’t share passwords or full payment card details.</p>
      </footer>
    </main>
  );
}
