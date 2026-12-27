
import { useEffect, useState } from "react";
import Sidebar from "./components/Sidebar";
import ChatWindow from "./components/ChatWindow";
import CartPanel from "./components/CartPanel";
import ToolActivity from "./components/ToolActivity";
import OrdersPanel from "./components/OrdersPanel";
import AuthPage from "./components/AuthPage";
import { sendMessage, getCart, removeCartItem } from "./services/api";
import "./App.css";

function App() {
  const [token, setToken] = useState(
    () => sessionStorage.getItem("twiggy_token") || ""
  );
  const [messages, setMessages] = useState([]);
  const [cart, setCart] = useState(null);
  const [tools, setTools] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    if (!token) return;

    const loadCart = async () => {
      try {
        const data = await getCart(token);
        setCart(data);
        setError("");
      } catch (err) {
        console.error("Cart loading error:", err);
        setError(
          err.response?.data?.detail ||
          "Unable to load your saved cart."
        );
      }
    };

    loadCart();
  }, [token]);

  const handleAuthenticated = (newToken) => {
    sessionStorage.setItem("twiggy_token", newToken);
    setToken(newToken);
    setMessages([]);
    setTools([]);
    setCart(null);
    setError("");
  };

  const handleLogout = () => {
    sessionStorage.removeItem("twiggy_token");
    setToken("");
    setMessages([]);
    setTools([]);
    setCart(null);
    setError("");
  };

  const refreshCart = async () => {
    if (!token) return;

    try {
      const data = await getCart(token);
      setCart(data);
      setError("");
    } catch (err) {
      console.error("Cart refresh error:", err);

      setError(
        err.response?.data?.detail ||
        "Unable to load your cart."
      );
    }
  };

  const handleRemoveItem = async (dishId) => {
    try {
      setLoading(true);
      setError("");

      await removeCartItem(token, dishId);
      await refreshCart();
    } catch (err) {
      console.error("Remove item error:", err);

      setError(
        err.response?.data?.detail ||
        "Unable to remove item from cart."
      );
    } finally {
      setLoading(false);
    }
  };

  const handleClearCart = async () => {
    if (!cart?.items?.length) return;

    const confirmed = window.confirm(
      "Are you sure you want to clear your entire cart?"
    );

    if (!confirmed) return;

    try {
      setLoading(true);
      setError("");

      for (const item of cart.items) {
        await removeCartItem(token, item.dish_id);
      }

      await refreshCart();
    } catch (err) {
      console.error("Clear cart error:", err);

      setError(
        err.response?.data?.detail ||
        "Unable to clear your cart."
      );

      await refreshCart();
    } finally {
      setLoading(false);
    }
  };

  const handleSend = async (message) => {
    if (!token) return;

    setError("");
    setLoading(true);

    setMessages((previous) => [
      ...previous,
      { role: "user", text: message }
    ]);

    try {
      const data = await sendMessage(token, message);

      setMessages((previous) => [
        ...previous,
        { role: "assistant", text: data.reply }
      ]);

      setTools(data.tool_trace || []);
      await refreshCart();
    } catch (err) {
      console.error("Agent request error:", err);

      setError(
        err.response?.data?.detail ||
        "Unable to contact Twiggy Genie."
      );
    } finally {
      setLoading(false);
    }
  };

  if (!token) {
    return <AuthPage onAuthenticated={handleAuthenticated} />;
  }

  return (
    <div className="app-layout">
      <Sidebar onLogout={handleLogout} />

      <div className="main-content">
        <ChatWindow
          messages={messages}
          onSend={handleSend}
          loading={loading}
        />

        <div className="right-panel">
          <CartPanel
            cart={cart}
            onRefresh={refreshCart}
            onRemove={handleRemoveItem}
            onClear={handleClearCart}
            loading={loading}
          />

          <ToolActivity tools={tools} />

          <OrdersPanel token={token} />
        </div>
      </div>

      {error && (
        <div className="error-message">
          {error}
          <button onClick={() => setError("")}>Dismiss</button>
        </div>
      )}
    </div>
  );
}

export default App;
