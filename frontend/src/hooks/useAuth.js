import { useState } from "react";
import api, { setAuthToken } from "../services/api";

export const useAuth = () => {
  const [token, setToken] = useState(localStorage.getItem("token") || null);

  const login = async (email, password) => {
    const resp = await api.post("/auth/login", { email, password });
    const jwt = resp.data.access_token;
    setToken(jwt);
    setAuthToken(jwt);
    localStorage.setItem("token", jwt);
  };

  const logout = () => {
    setToken(null);
    setAuthToken(null);
    localStorage.removeItem("token");
  };

  return { token, login, logout };
};
