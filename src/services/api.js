import axios from "axios";

const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || "http://localhost:8000/api",
  timeout: 60000,
  headers: {
    "Content-Type": "application/json",
  },
});

export async function analyzeArticle(formData) {
  const response = await api.post("/analysis/", formData, {
    headers: {
      "Content-Type": "multipart/form-data",
    },
  });

  return response.data;
}

export default api;
