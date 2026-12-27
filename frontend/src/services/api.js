
import axios from "axios";

const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL || "http://127.0.0.1:8000",
  headers: {
    "Content-Type": "application/json"
  }
});

export const sendMessage = async (token, message) => {
  const response = await api.post(
    "/api/agent/chat",
    { message },
    {
      headers: {
        Authorization: `Bearer ${token}`
      }
    }
  );

  return response.data;
};

export const getCart = async (token) => {
  const response = await api.get("/api/cart", {
    headers: {
      Authorization: `Bearer ${token}`
    }
  });

  return response.data;
};

export const removeCartItem = async (token, dishId) => {
  const response = await api.delete(
    `/api/cart/items/${dishId}`,
    {
      headers: {
        Authorization: `Bearer ${token}`
      }
    }
  );

  return response.data;
};

export const getOrderStatus = async (token, orderId) => {
  const response = await api.get(
    `/api/orders/${orderId}/track`,
    {
      headers: {
        Authorization: `Bearer ${token}`
      }
    }
  );

  return response.data;
};

export const cancelOrder = async (token, orderId) => {
  const response = await api.post(
    `/api/orders/${orderId}/cancel`,
    {},
    {
      headers: {
        Authorization: `Bearer ${token}`
      }
    }
  );

  return response.data;
};

export const registerUser = async (userData) => {
  const response = await api.post("/api/auth/register", userData);
  return response.data;
};

export const loginUser = async (credentials) => {
  const response = await api.post("/api/auth/login", credentials);
  return response.data;
};

export const getMyProfile = async (token) => {
  const response = await api.get("/api/auth/me", {
    headers: {
      Authorization: `Bearer ${token}`
    }
  });

  return response.data;
};

export default api;
