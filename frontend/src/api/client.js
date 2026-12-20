import axios from "axios";
import { auth } from "../firebase";

const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || "https://backend-service-278839010965.us-central1.run.app",
});

api.interceptors.request.use(async (config) => {
  const user = auth.currentUser;
  if (!user) throw new Error("Please sign in again.");
  config.headers.Authorization = `Bearer ${await user.getIdToken()}`;
  return config;
});

export default api;
