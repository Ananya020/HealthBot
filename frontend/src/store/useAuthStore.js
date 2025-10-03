import { create } from "zustand";

export const useAuthStore = create((set) => ({
  token: localStorage.getItem("token") || null,
  user: null,

  login: (token, user) =>
    set(() => {
      localStorage.setItem("token", token);
      return { token, user };
    }),

  logout: () =>
    set(() => {
      localStorage.removeItem("token");
      return { token: null, user: null };
    }),
}));
