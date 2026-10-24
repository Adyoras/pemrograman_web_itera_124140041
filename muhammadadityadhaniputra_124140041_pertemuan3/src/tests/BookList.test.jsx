import { fireEvent, render, screen } from "@testing-library/react";
import { describe, expect, it, vi } from "vitest";
import BookList from "../components/BookList.jsx";

const books = [
  {
    id: "book-1",
    title: "Laskar Pelangi",
    author: "Andrea Hirata",
    status: "reading",
    createdAt: "2026-10-01T00:00:00.000Z",
  },
];

describe("BookList", () => {
  it("menampilkan pesan saat daftar buku kosong", () => {
    render(<BookList books={[]} onEdit={vi.fn()} onDelete={vi.fn()} />);

    expect(screen.getByText("Rakmu belum berisi buku")).toBeInTheDocument();
  });

  it("menampilkan buku dan meneruskan aksi edit serta hapus", () => {
    const onEdit = vi.fn();
    const onDelete = vi.fn();
    render(<BookList books={books} onEdit={onEdit} onDelete={onDelete} />);

    expect(screen.getByRole("heading", { name: "Laskar Pelangi" })).toBeInTheDocument();
    fireEvent.click(screen.getByRole("button", { name: "Edit" }));
    fireEvent.click(screen.getByRole("button", { name: "Hapus" }));

    expect(onEdit).toHaveBeenCalledWith(books[0]);
    expect(onDelete).toHaveBeenCalledWith("book-1");
  });
});
