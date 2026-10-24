import PropTypes from "prop-types";
import { BOOK_STATUSES } from "../constants.js";

const filters = [{ value: "all", label: "Semua" }, ...BOOK_STATUSES];

export default function BookFilter({ status, search, onStatusChange, onSearchChange }) {
  return (
    <section className="filter-panel" aria-label="Cari dan filter buku">
      <label className="search-field" htmlFor="book-search">
        <span aria-hidden="true">⌕</span>
        <input
          id="book-search"
          type="search"
          value={search}
          onChange={(event) => onSearchChange(event.target.value)}
          placeholder="Cari judul atau penulis..."
        />
      </label>
      <div className="filter-buttons" role="group" aria-label="Filter status buku">
        {filters.map(({ value, label }) => (
          <button
            className={`filter-button ${status === value ? "selected" : ""}`}
            type="button"
            key={value}
            aria-pressed={status === value}
            onClick={() => onStatusChange(value)}
          >
            {label}
          </button>
        ))}
      </div>
    </section>
  );
}

BookFilter.propTypes = {
  status: PropTypes.oneOf(["all", "owned", "reading", "wishlist"]).isRequired,
  search: PropTypes.string.isRequired,
  onStatusChange: PropTypes.func.isRequired,
  onSearchChange: PropTypes.func.isRequired,
};
