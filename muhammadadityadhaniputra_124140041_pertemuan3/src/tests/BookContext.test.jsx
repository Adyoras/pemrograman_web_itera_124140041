import { fireEvent, render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";
import { BookProvider, useBooks } from "../context/BookContext.jsx";

function BookCount() {
  const { books, addBook, updateBook, deleteBook } = useBooks();

  return (
    <div>
      <span>{books.length}</span>
      <button onClick={() => addBook({ title: "Bumi", author: "Tere Liye", status: "owned" })}>
        Tambah
      </button>
      <button onClick={() => updateBook(books[0]?.id, { status: "reading" })}>
        Ubah
      </button>
      <button onClick={() => deleteBook(books[0]?.id)}>Hapus</button>
      <span>{books[0]?.status}</span>
    </div>
  );
}

BookCount.propTypes = {};

describe("BookContext", () => {
  it("membagikan aksi tambah, edit, dan hapus ke komponen", () => {
    window.localStorage.clear();
    render(
      <BookProvider>
        <BookCount />
      </BookProvider>
    );

    fireEvent.click(screen.getByRole("button", { name: "Tambah" }));
    expect(screen.getByText("1")).toBeInTheDocument();
    expect(screen.getByText("owned")).toBeInTheDocument();

    fireEvent.click(screen.getByRole("button", { name: "Ubah" }));
    expect(screen.getByText("reading")).toBeInTheDocument();

    fireEvent.click(screen.getByRole("button", { name: "Hapus" }));
    expect(screen.getByText("0")).toBeInTheDocument();
  });
});
