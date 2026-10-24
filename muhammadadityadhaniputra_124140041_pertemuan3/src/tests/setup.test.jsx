import { describe, expect, it } from "vitest";
import { render, screen } from "@testing-library/react";
import { MemoryRouter } from "react-router-dom";
import Layout from "../components/Layout.jsx";

describe("Layout", () => {
  it("menampilkan tautan navigasi dan isi halaman", () => {
    render(
      <MemoryRouter>
        <Layout><p>Konten koleksi</p></Layout>
      </MemoryRouter>
    );

    expect(screen.getByRole("link", { name: "Koleksi" })).toBeInTheDocument();
    expect(screen.getByText("Konten koleksi")).toBeInTheDocument();
  });
});
