import { useMemo } from "react";

export default function useBookStats(books) {
  return useMemo(
    () =>
      books.reduce(
        (stats, book) => ({
          ...stats,
          total: stats.total + 1,
          [book.status]: stats[book.status] + 1,
        }),
        { total: 0, owned: 0, reading: 0, wishlist: 0 }
      ),
    [books]
  );
}
