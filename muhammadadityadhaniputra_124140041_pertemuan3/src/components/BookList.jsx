import PropTypes from "prop-types";
import BookCard from "./BookCard.jsx";
import { bookShape } from "../propTypes.js";

export default function BookList({ books, onEdit, onDelete }) {
  if (books.length === 0) {
    return (
      <div className="empty-books">
        <span className="empty-illustration" aria-hidden="true">▧</span>
        <h3>Rakmu belum berisi buku</h3>
        <p>Tambahkan buku pertama, lalu catat apakah buku itu sudah ada, sedang dibaca, atau masih di wishlist.</p>
      </div>
    );
  }

  return (
    <div className="book-list">
      {books.map((book) => (
        <BookCard book={book} key={book.id} onEdit={onEdit} onDelete={onDelete} />
      ))}
    </div>
  );
}

BookList.propTypes = {
  books: PropTypes.arrayOf(bookShape).isRequired,
  onEdit: PropTypes.func.isRequired,
  onDelete: PropTypes.func.isRequired,
};
