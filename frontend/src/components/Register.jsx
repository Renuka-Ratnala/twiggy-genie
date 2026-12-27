
import { useState } from "react";
import { registerUser } from "../services/api";
import { Mail, Lock, MapPin, ArrowRight } from "lucide-react";

function Register({ onAuthenticated, onSwitchToLogin }) {
  const [form, setForm] = useState({
    email: "",
    password: "",
    city: "",
    diet: "veg",
    allergens: "",
    default_budget: "500"
  });

  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const updateField = (field, value) => {
    setForm(previous => ({ ...previous, [field]: value }));
  };

  const handleSubmit = async (event) => {
    event.preventDefault();
    setLoading(true);
    setError("");

    try {
      const data = await registerUser({
        ...form,
        allergens: form.allergens
          .split(",")
          .map(item => item.trim())
          .filter(Boolean),
        default_budget: Number(form.default_budget)
      });

      onAuthenticated(data.token);
    } catch (err) {
      setError(
        err.response?.data?.detail ||
        "Registration failed. Please try again."
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <form className="auth-form" onSubmit={handleSubmit}>
      <h2>Create your account</h2>
      <p>Set up your food preferences and let Twiggy handle the rest.</p>

      <label>Email address</label>
      <div className="auth-input">
        <Mail size={18} />
        <input
          type="email"
          value={form.email}
          onChange={e => updateField("email", e.target.value)}
          placeholder="you@example.com"
          required
        />
      </div>

      <label>Password</label>
      <div className="auth-input">
        <Lock size={18} />
        <input
          type="password"
          minLength={8}
          maxLength={72}
          value={form.password}
          onChange={e => updateField("password", e.target.value)}
          placeholder="At least 8 characters"
          required
        />
      </div>

      <label>City</label>
      <div className="auth-input">
        <MapPin size={18} />
        <input
          value={form.city}
          onChange={e => updateField("city", e.target.value)}
          placeholder="Bengaluru"
          required
        />
      </div>

      <label>Dietary preference</label>
      <select
        value={form.diet}
        onChange={e => updateField("diet", e.target.value)}
      >
        <option value="veg">Vegetarian</option>
        <option value="jain">Jain</option>
        <option value="eggetarian">Eggetarian</option>
        <option value="nonveg">Non-vegetarian</option>
      </select>

      <label>Allergens</label>
      <input
        className="auth-text-input"
        value={form.allergens}
        onChange={e => updateField("allergens", e.target.value)}
        placeholder="Peanuts, dairy (comma separated)"
      />

      <label>Default budget (₹)</label>
      <input
        className="auth-text-input"
        type="number"
        min="0"
        value={form.default_budget}
        onChange={e => updateField("default_budget", e.target.value)}
        required
      />

      {error && <p className="auth-error">{error}</p>}

      <button className="auth-submit" type="submit" disabled={loading}>
        {loading ? "Creating account..." : "Create account"}
        {!loading && <ArrowRight size={18} />}
      </button>

      <div className="auth-switch">
        <span>Already have an account?</span>
        <button type="button" onClick={onSwitchToLogin}>
          Sign in
        </button>
      </div>
    </form>
  );
}

export default Register;
