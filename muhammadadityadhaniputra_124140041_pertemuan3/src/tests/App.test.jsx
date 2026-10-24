import { fireEvent, render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";
import App from "../App.jsx";

describe("App", () => {
  it("membuka halaman statistik dari navigasi", () => {
    window.localStorage.clear();
    render(<App />);

    fireEvent.click(screen.getByRole("link", { name: "Statistik" }));

    expect(screen.getByRole("heading", { name: "Statistik rak" })).toBeInTheDocument();
    expect(screen.getByText("Tambahkan buku di halaman Koleksi untuk mulai melihat statistik.")).toBeInTheDocument();
  });
});
