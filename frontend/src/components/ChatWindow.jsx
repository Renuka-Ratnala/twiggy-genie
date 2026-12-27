
import { useState } from "react";
import { Send, Sparkles } from "lucide-react";
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";

function ChatWindow({ messages, onSend, loading }) {
  const [input, setInput] = useState("");

  const handleSubmit = (e) => {
    e.preventDefault();

    if (!input.trim() || loading) return;

    onSend(input.trim());
    setInput("");
  };

  return (
    <main className="chat-window">
      <header className="chat-header">
        <div>
          <h2>Your Food Assistant</h2>
          <p>Tell me what you're craving today.</p>
        </div>
        <span className="online-status">● ONLINE</span>
      </header>

      <div className="messages">
        {messages.length === 0 && (
          <div className="welcome">
            <div className="welcome-icon">
              <Sparkles size={30} />
            </div>
            <h1>What's on your mind?</h1>
            <p>Discover restaurants, explore menus and order food.</p>
          </div>
        )}

        {messages.map((message, index) => (
          <div key={index} className={`message ${message.role}`}>
            {message.role === "assistant" ? (
              <ReactMarkdown remarkPlugins={[remarkGfm]}>
                {message.text}
              </ReactMarkdown>
            ) : (
              message.text
            )}
          </div>
        ))}

        {loading && (
          <div className="message assistant">
            Twiggy is thinking...
          </div>
        )}
      </div>

      <form className="chat-input" onSubmit={handleSubmit}>
        <input
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="Ask Twiggy to find something delicious..."
        />
        <button type="submit" disabled={loading || !input.trim()}>
          <Send size={18} />
        </button>
      </form>
    </main>
  );
}

export default ChatWindow;
