
import { useState } from "react";
import { loginUser } from "../services/api";
import { Mail, Lock, ArrowRight } from "lucide-react";

function Login({ onAuthenticated, onSwitchToRegister }) {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleSubmit = async (event) => {
    event.preventDefault();
    setLoading(true);
    setError("");

    try {
      const data = await loginUser({ email, password });
      onAuthenticated(data.token);
    } catch (err) {
      setError(
        err.response?.data?.detail ||
        "Login failed. Please try again."
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <form className="auth-form" onSubmit={handleSubmit}>
      <h2>Welcome back</h2>
      <p>Sign in to continue your food journey.</p>

      <label>Email address</label>
      <div className="auth-input">
        <Mail size={18} />
        <input
          type="email"
          value={email}
          onChange={(e) => setEmail(e.target.value)}
          placeholder="you@example.com"
          required
        />
      </div>

      <label>Password</label>
      <div className="auth-input">
        <Lock size={18} />
        <input
          type="password"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
          placeholder="Enter your password"
          required
        />
      </div>

      {error && <p className="auth-error">{error}</p>}

      <button
        className="auth-submit"
        type="submit"
        disabled={loading}
      >
        {loading ? "Signing in..." : "Sign in"}
        {!loading && <ArrowRight size={18} />}
      </button>

      <div className="auth-switch">
        <span>Don't have an account?</span>
        <button
          type="button"
          onClick={onSwitchToRegister}
        >
          Create account
        </button>
      </div>
    </form>
  );
}

export default Login;
