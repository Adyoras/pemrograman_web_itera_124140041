import { act, renderHook, waitFor } from "@testing-library/react";
import { beforeEach, describe, expect, it } from "vitest";
import useLocalStorage from "../hooks/useLocalStorage.js";

beforeEach(() => {
  window.localStorage.clear();
});

describe("useLocalStorage", () => {
  it("membaca data yang sudah tersimpan", () => {
    window.localStorage.setItem("test-books", JSON.stringify([{ title: "Bumi" }]));
    const { result } = renderHook(() => useLocalStorage("test-books", []));

    expect(result.current[0]).toEqual([{ title: "Bumi" }]);
  });

  it("menyimpan perubahan nilai ke localStorage", async () => {
    const { result } = renderHook(() => useLocalStorage("test-books", []));

    act(() => {
      result.current[1]([{ title: "Bumi" }]);
    });

    await waitFor(() => {
      expect(JSON.parse(window.localStorage.getItem("test-books"))).toEqual([
        { title: "Bumi" },
      ]);
    });
  });
});
