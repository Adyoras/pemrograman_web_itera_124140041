import PropTypes from "prop-types";
import { STATUS_LABELS } from "../constants.js";
import { bookShape } from "../propTypes.js";

export default function BookCard({ book, onEdit, onDelete }) {
  return (
    <article className={`book-card book-${book.status}`}>
      <div className="book-cover" aria-hidden="true">
        <span className="cover-lines"></span>
        <span className="cover-letter">{book.title.trim().charAt(0).toUpperCase()}</span>
        <span className="cover-spine"></span>
      </div>
      <div className="book-info">
        <span className={`status-tag status-${book.status}`}>{STATUS_LABELS[book.status]}</span>
        <h3>{book.title}</h3>
        <p className="book-author">{book.author}</p>
        <div className="book-actions">
          <button type="button" className="link-button" onClick={() => onEdit(book)}>
            Edit
          </button>
          <span className="action-divider" aria-hidden="true">·</span>
          <button type="button" className="link-button link-delete" onClick={() => onDelete(book.id)}>
            Hapus
          </button>
        </div>
      </div>
    </article>
  );
}

BookCard.propTypes = {
  book: bookShape.isRequired,
  onEdit: PropTypes.func.isRequired,
  onDelete: PropTypes.func.isRequired,
};
