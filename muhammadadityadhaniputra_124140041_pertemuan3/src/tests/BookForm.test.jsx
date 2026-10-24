import { fireEvent, render, screen } from "@testing-library/react";
import { describe, expect, it, vi } from "vitest";
import BookForm from "../components/BookForm.jsx";

describe("BookForm", () => {
  it("menampilkan pesan jika judul dan penulis belum diisi", () => {
    render(<BookForm onSave={vi.fn()} />);

    fireEvent.click(screen.getByRole("button", { name: "Simpan buku" }));

    expect(screen.getByText("Judul buku wajib diisi.")).toBeInTheDocument();
    expect(screen.getByText("Nama penulis wajib diisi.")).toBeInTheDocument();
  });

  it("mengirim data buku yang sudah diisi", () => {
    const onSave = vi.fn();
    render(<BookForm onSave={onSave} />);

    fireEvent.change(screen.getByLabelText("Judul buku"), {
      target: { value: "Laskar Pelangi" },
    });
    fireEvent.change(screen.getByLabelText("Nama penulis"), {
      target: { value: "Andrea Hirata" },
    });
    fireEvent.change(screen.getByLabelText("Status buku"), {
      target: { value: "reading" },
    });
    fireEvent.click(screen.getByRole("button", { name: "Simpan buku" }));

    expect(onSave).toHaveBeenCalledWith({
      title: "Laskar Pelangi",
      author: "Andrea Hirata",
      status: "reading",
    });
  });
});
