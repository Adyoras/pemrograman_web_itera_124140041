import { createContext, useCallback, useContext, useMemo } from "react";
import PropTypes from "prop-types";
import useLocalStorage from "../hooks/useLocalStorage.js";

const BookContext = createContext(null);
const STORAGE_KEY = "rak-cerita-books";

export function BookProvider({ children }) {
  const [savedBooks, setSavedBooks] = useLocalStorage(STORAGE_KEY, []);
  const books = Array.isArray(savedBooks)
    ? savedBooks.filter(
        (book) =>
          book &&
          typeof book.id === "string" &&
          typeof book.title === "string" &&
          typeof book.author === "string" &&
          ["owned", "reading", "wishlist"].includes(book.status)
      )
    : [];

  // Context dipakai supaya daftar buku tetap sama di halaman koleksi dan statistik.
  const addBook = useCallback(
    (details) => {
      const newBook = {
        ...details,
        id: globalThis.crypto?.randomUUID?.() ?? `${Date.now()}-${Math.random().toString(36).slice(2, 8)}`,
        createdAt: new Date().toISOString(),
      };
      setSavedBooks((current) => [...(Array.isArray(current) ? current : []), newBook]);
    },
    [setSavedBooks]
  );

  const updateBook = useCallback(
    (id, changes) => {
      setSavedBooks((current) =>
        (Array.isArray(current) ? current : []).map((book) =>
          book.id === id ? { ...book, ...changes } : book
        )
      );
    },
    [setSavedBooks]
  );

  const deleteBook = useCallback(
    (id) => {
      setSavedBooks((current) =>
        (Array.isArray(current) ? current : []).filter((book) => book.id !== id)
      );
    },
    [setSavedBooks]
  );

  const value = useMemo(
    () => ({ books, addBook, updateBook, deleteBook }),
    [books, addBook, updateBook, deleteBook]
  );

  return <BookContext.Provider value={value}>{children}</BookContext.Provider>;
}

BookProvider.propTypes = {
  children: PropTypes.node.isRequired,
};

export function useBooks() {
  const context = useContext(BookContext);
  if (!context) throw new Error("useBooks harus digunakan di dalam BookProvider.");
  return context;
}
