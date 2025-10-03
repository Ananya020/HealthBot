import axios from "axios";
import { useAuthStore } from "../store/useAuthStore";

const BASE_URL = import.meta.env.VITE_API_BASE_URL || "http://localhost:8000";

const useApi = () => {
  const { token } = useAuthStore();
  const api = axios.create({ baseURL: BASE_URL });
  if (token) api.defaults.headers.common["Authorization"] = `Bearer ${token}`;
  return api;
};

export default useApi;
