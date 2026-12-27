
import {
  Utensils,
  MessageSquare,
  ShoppingBag,
  Sparkles,
  LogOut
} from "lucide-react";

function Sidebar({ onLogout }) {
  return (
    <aside className="sidebar">
      <div className="brand">
        <div className="brand-icon">
          <Utensils size={22} />
        </div>

        <div>
          <h2>Twiggy Genie</h2>
          <span>AI FOOD ASSISTANT</span>
        </div>
      </div>

      <div className="sidebar-section">
        <p className="section-label">WORKSPACE</p>

        <button className="nav-item active" type="button">
          <MessageSquare size={18} />
          <span>New Conversation</span>
        </button>

        <button className="nav-item" type="button">
          <ShoppingBag size={18} />
          <span>My Orders</span>
        </button>
      </div>

      <div className="sidebar-footer">
        <div className="sidebar-ai-status">
          <div className="status-indicator" />

          <div>
            <strong>Twiggy AI</strong>
            <span>Your food assistant is ready</span>
          </div>

          <Sparkles size={17} className="ai-sparkle" />
        </div>

        <div className="sidebar-account">
          <div className="account-avatar">TG</div>

          <div className="account-details">
            <strong>Your Account</strong>
            <span>Signed in</span>
          </div>

          <button
            className="logout-icon"
            type="button"
            onClick={onLogout}
            title="Sign out"
            aria-label="Sign out"
          >
            <LogOut size={18} />
          </button>
        </div>
      </div>
    </aside>
  );
}

export default Sidebar;
