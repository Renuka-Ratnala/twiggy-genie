
import { Sparkles, Utensils, ArrowRight, ShieldCheck, Zap } from "lucide-react";
import Login from "./Login";
import Register from "./Register";

import { useState } from "react";

function AuthPage({ onAuthenticated }) {
  const [mode, setMode] = useState("login");

  return (
    <div className="auth-page">
      <div className="auth-shell">

        <section className="auth-visual">
          <div className="auth-visual-brand">
            <div className="auth-brand-icon">
              <Utensils size={23} />
            </div>
            <span>Twiggy Genie</span>
          </div>

          <div className="auth-visual-content">
            <div className="auth-eyebrow">
              <Sparkles size={15} />
              YOUR PERSONAL AI FOOD ASSISTANT
            </div>

            <h1>
              Cravings meet
              <span> intelligence.</span>
            </h1>

            <p>
              Discover restaurants, explore menus and order your
              favourite meals through a smarter food experience.
            </p>

            <div className="auth-feature-list">
              <div className="auth-feature">
                <div className="feature-icon">
                  <Zap size={18} />
                </div>
                <div>
                  <strong>AI-powered ordering</strong>
                  <span>Just tell us what you're craving.</span>
                </div>
              </div>

              <div className="auth-feature">
                <div className="feature-icon">
                  <ShieldCheck size={18} />
                </div>
                <div>
                  <strong>Orders with confidence</strong>
                  <span>Your preferences and allergies matter.</span>
                </div>
              </div>
            </div>
          </div>

          <div className="auth-visual-bottom">
            <span>SMARTER CHOICES. BETTER MEALS.</span>
            <span>© 2026 TWIGGY GENIE</span>
          </div>
        </section>

        <section className="auth-form-section">
          <div className="auth-form-wrapper">
            <div className="auth-mobile-brand">
              <Utensils size={21} />
              <span>Twiggy Genie</span>
            </div>

            <div className="auth-heading">
              <span className="auth-welcome">
                {mode === "login" ? "WELCOME BACK" : "GET STARTED"}
              </span>

              <h2>
                {mode === "login"
                  ? "Sign in to Twiggy"
                  : "Create your account"}
              </h2>

              <p>
                {mode === "login"
                  ? "Your next favourite meal is just a conversation away."
                  : "A smarter way to discover and order food starts here."}
              </p>
            </div>

            {mode === "login" ? (
              <Login
                onAuthenticated={onAuthenticated}
                onSwitchToRegister={() => setMode("register")}
              />
            ) : (
              <Register
                onAuthenticated={onAuthenticated}
                onSwitchToLogin={() => setMode("login")}
              />
            )}

            <div className="auth-secure-note">
              <ShieldCheck size={15} />
              Secure authentication powered by Twiggy Genie
            </div>
          </div>
        </section>

      </div>
    </div>
  );
}

export default AuthPage;
