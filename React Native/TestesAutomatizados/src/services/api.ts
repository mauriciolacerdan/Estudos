import axios from "axios";

// API usada nos exemplos de requisição HTTP.
const api = axios.create({
  baseURL: "https://sujeitoprogramador.com",
});

export default api;