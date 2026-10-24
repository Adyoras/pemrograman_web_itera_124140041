import { useEffect, useState } from "react";
import PropTypes from "prop-types";
import { BOOK_STATUSES } from "../constants.js";
import { bookShape } from "../propTypes.js";

const emptyForm = { title: "", author: "", status: "owned" };

export default function BookForm({ book = null, onSave, onCancel = () => {} }) {
  const [form, setForm] = useState(emptyForm);
  const [errors, setErrors] = useState({});

  useEffect(() => {
    setForm(
      book
        ? { title: book.title, author: book.author, status: book.status }
        : emptyForm
    );
    setErrors({});
  }, [book]);

  const handleChange = (event) => {
    const { name, value } = event.target;
    setForm((current) => ({ ...current, [name]: value }));
    setErrors((current) => ({ ...current, [name]: "" }));
  };

  const handleSubmit = (event) => {
    event.preventDefault();
    const title = form.title.trim();
    const author = form.author.trim();
    const nextErrors = {};

    if (!title) nextErrors.title = "Judul buku wajib diisi.";
    if (!author) nextErrors.author = "Nama penulis wajib diisi.";

    setErrors(nextErrors);
    if (Object.keys(nextErrors).length > 0) return;

    onSave({ title, author, status: form.status });
    if (!book) setForm(emptyForm);
  };

  const handleCancel = () => {
    setForm(emptyForm);
    setErrors({});
    onCancel();
  };

  return (
    <form className="book-form" onSubmit={handleSubmit} noValidate>
      <div className="form-heading">
        <span className="form-mark" aria-hidden="true">{book ? "✎" : "+"}</span>
        <div>
          <p className="eyebrow">{book ? "PERBARUI CATATAN" : "TAMBAHKAN KE RAK"}</p>
          <h2>{book ? "Edit buku" : "Buku baru"}</h2>
        </div>
      </div>

      <div className="field">
        <label htmlFor="book-title">Judul buku</label>
        <input
          id="book-title"
          name="title"
          value={form.title}
          onChange={handleChange}
          placeholder="Contoh: Laskar Pelangi"
          aria-invalid={Boolean(errors.title)}
          aria-describedby={errors.title ? "title-error" : undefined}
        />
        {errors.title && <p className="field-error" id="title-error">{errors.title}</p>}
      </div>

      <div className="field">
        <label htmlFor="book-author">Nama penulis</label>
        <input
          id="book-author"
          name="author"
          value={form.author}
          onChange={handleChange}
          placeholder="Contoh: Andrea Hirata"
          aria-invalid={Boolean(errors.author)}
          aria-describedby={errors.author ? "author-error" : undefined}
        />
        {errors.author && <p className="field-error" id="author-error">{errors.author}</p>}
      </div>

      <div className="field">
        <label htmlFor="book-status">Status buku</label>
        <select id="book-status" name="status" value={form.status} onChange={handleChange}>
          {BOOK_STATUSES.map(({ value, label }) => (
            <option value={value} key={value}>{label}</option>
          ))}
        </select>
      </div>

      <div className="form-actions">
        <button className="button button-primary" type="submit">
          {book ? "Simpan perubahan" : "Simpan buku"}
          <span aria-hidden="true">↗</span>
        </button>
        {book && (
          <button className="button button-quiet" type="button" onClick={handleCancel}>
            Batal
          </button>
        )}
      </div>
    </form>
  );
}

BookForm.propTypes = {
  book: bookShape,
  onSave: PropTypes.func.isRequired,
  onCancel: PropTypes.func,
};

