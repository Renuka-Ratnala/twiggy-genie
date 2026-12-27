
import { useState } from "react";
import { PackageCheck, Search, XCircle, RefreshCw } from "lucide-react";
import { getOrderStatus, cancelOrder } from "../services/api";

function OrdersPanel({ token }) {
  const [orderId, setOrderId] = useState("");
  const [order, setOrder] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [message, setMessage] = useState("");

  const handleTrack = async () => {
    if (!orderId.trim()) {
      setError("Enter an order ID first.");
      return;
    }

    setLoading(true);
    setError("");
    setMessage("");

    try {
      const data = await getOrderStatus(token, orderId.trim());
      setOrder(data);
    } catch (err) {
      setError(err.response?.data?.detail || "Unable to track order.");
      setOrder(null);
    } finally {
      setLoading(false);
    }
  };

  const handleCancel = async () => {
    if (!order) return;

    const confirmed = window.confirm(
      "Are you sure you want to cancel this order?"
    );

    if (!confirmed) return;

    setLoading(true);
    setError("");
    setMessage("");

    try {
      const data = await cancelOrder(token, orderId.trim());
      setOrder(data);
      setMessage("Order cancellation request completed.");
    } catch (err) {
      setError(err.response?.data?.detail || "Unable to cancel order.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <section className="orders-panel">
      <div className="panel-heading">
        <div>
          <h3>Track Your Order</h3>
          <p>Check your latest order status</p>
        </div>
        <PackageCheck size={21} />
      </div>

      <div className="order-search">
        <input
          value={orderId}
          onChange={(event) => setOrderId(event.target.value)}
          placeholder="Enter your order ID"
        />

        <button onClick={handleTrack} disabled={loading}>
          <Search size={17} />
          Track
        </button>
      </div>

      {loading && <p>Processing your request...</p>}
      {error && <p className="order-error">{error}</p>}
      {message && <p className="order-success">{message}</p>}

      {order && (
        <div className="order-details">
          <div>
            <span>Order ID</span>
            <strong>{order.order_id || order.id || orderId}</strong>
          </div>

          <div>
            <span>Total Amount</span>
            <strong>₹{order.total_amount ?? order.total ?? "N/A"}</strong>
          </div>

          <div>
            <span>Order Status</span>
            <strong className="order-status">{order.status}</strong>
          </div>

          {["PLACED", "ACCEPTED", "PREPARING"].includes(order.status) && (
            <button
              className="cancel-order-button"
              onClick={handleCancel}
              disabled={loading}
            >
              <XCircle size={17} />
              Cancel Order
            </button>
          )}

          <button
            className="refresh-order-button"
            onClick={handleTrack}
            disabled={loading}
          >
            <RefreshCw size={16} />
            Refresh Status
          </button>
        </div>
      )}
    </section>
  );
}

export default OrdersPanel;
