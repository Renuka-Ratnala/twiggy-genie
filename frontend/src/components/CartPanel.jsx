
import {
  ShoppingCart,
  RefreshCw,
  Trash2,
  X
} from "lucide-react";

function CartPanel({
  cart,
  onRefresh,
  onRemove,
  onClear,
  loading
}) {
  const items = cart?.items || [];
  const total = cart?.total_amount ?? cart?.total ?? 0;

  return (
    <aside className="cart-panel">
      <div className="panel-heading">
        <div>
          <h3>Your Cart</h3>
          <p>
            {items.length} {items.length === 1 ? "item" : "items"}
          </p>
        </div>

        <div className="cart-actions">
          <button
            className="icon-button"
            onClick={onRefresh}
            disabled={loading}
            title="Refresh cart"
            type="button"
          >
            <RefreshCw size={17} />
          </button>

          {items.length > 0 && (
            <button
              className="icon-button clear-cart-button"
              onClick={onClear}
              disabled={loading}
              title="Clear entire cart"
              type="button"
            >
              <Trash2 size={17} />
            </button>
          )}
        </div>
      </div>

      {items.length === 0 ? (
        <div className="empty-cart">
          <ShoppingCart size={35} />
          <h4>Your cart is empty</h4>
          <p>Ask Twiggy to find something delicious.</p>
        </div>
      ) : (
        <div className="cart-items">
          {items.map((item) => (
            <div className="cart-item" key={item.dish_id}>
              <div className="cart-item-info">
                <strong>{item.dish_name || item.name}</strong>
                <p>Quantity: {item.quantity}</p>
              </div>

              <div className="cart-item-actions">
                <strong>
                  ₹{item.subtotal ?? (item.unit_price ?? item.price ?? 0) * item.quantity}
                </strong>

                <button
                  className="remove-item-button"
                  onClick={() => onRemove(item.dish_id)}
                  disabled={loading}
                  title={`Remove ${item.dish_name || item.name}`}
                  type="button"
                >
                  <X size={16} />
                </button>
              </div>
            </div>
          ))}
        </div>
      )}

      <div className="cart-total">
        <span>Total amount</span>
        <strong>₹{total}</strong>
      </div>

      {loading && (
        <p className="cart-loading">
          Updating your cart...
        </p>
      )}
    </aside>
  );
}

export default CartPanel;
