import { renderHook } from "@testing-library/react";
import { describe, expect, it } from "vitest";
import useBookStats from "../hooks/useBookStats.js";

describe("useBookStats", () => {
  it("menghitung jumlah buku pada tiap status", () => {
    const books = [
      { id: "a", status: "owned" },
      { id: "b", status: "reading" },
      { id: "c", status: "reading" },
      { id: "d", status: "wishlist" },
    ];
    const { result } = renderHook(() => useBookStats(books));

    expect(result.current).toEqual({ total: 4, owned: 1, reading: 2, wishlist: 1 });
  });
});
