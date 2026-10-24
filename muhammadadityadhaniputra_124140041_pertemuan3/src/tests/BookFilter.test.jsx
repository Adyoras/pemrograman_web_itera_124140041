import { fireEvent, render, screen } from "@testing-library/react";
import { describe, expect, it, vi } from "vitest";
import BookFilter from "../components/BookFilter.jsx";

describe("BookFilter", () => {
  it("meminta daftar untuk menampilkan status yang dipilih", () => {
    const onStatusChange = vi.fn();
    render(
      <BookFilter
        status="all"
        search=""
        onStatusChange={onStatusChange}
        onSearchChange={vi.fn()}
      />
    );

    fireEvent.click(screen.getByRole("button", { name: "Sedang dibaca" }));

    expect(onStatusChange).toHaveBeenCalledWith("reading");
  });

  it("meneruskan teks pencarian", () => {
    const onSearchChange = vi.fn();
    render(
      <BookFilter
        status="all"
        search=""
        onStatusChange={vi.fn()}
        onSearchChange={onSearchChange}
      />
    );

    fireEvent.change(screen.getByPlaceholderText("Cari judul atau penulis..."), {
      target: { value: "Andrea" },
    });

    expect(onSearchChange).toHaveBeenCalledWith("Andrea");
  });
});
