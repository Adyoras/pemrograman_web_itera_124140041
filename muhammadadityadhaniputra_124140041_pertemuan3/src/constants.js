export const BOOK_STATUSES = [
  { value: "owned", label: "Dimiliki" },
  { value: "reading", label: "Sedang dibaca" },
  { value: "wishlist", label: "Ingin dibeli" },
];

export const STATUS_LABELS = Object.fromEntries(
  BOOK_STATUSES.map(({ value, label }) => [value, label])
);
