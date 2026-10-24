import { useEffect, useState } from "react";

import BookForm from "../components/BookForm.jsx";
import BookFilter from "../components/BookFilter.jsx";
import BookList from "../components/BookList.jsx";
import { useBooks } from "../context/BookContext.jsx";
import useBookStats from "../hooks/useBookStats.js";

export default function Home() {
  const { books, addBook, updateBook, deleteBook } = useBooks();
  const [filter, setFilter] = useState("all");
  const [search, setSearch] = useState("");
  const [editingBook, setEditingBook] = useState(null);
  const [notice, setNotice] = useState("");
  const stats = useBookStats(books);

  useEffect(() => {
    document.title = "Koleksi Buku — Rak Cerita";
  }, []);

  const visibleBooks = books.filter((book) => {
    const matchesStatus = filter === "all" || book.status === filter;
    const query = search.trim().toLocaleLowerCase("id-ID");
    const matchesSearch = `${book.title} ${book.author}`.toLocaleLowerCase("id-ID").includes(query);
    return matchesStatus && matchesSearch;
  });

  const handleSave = (details) => {
    if (editingBook) {
      updateBook(editingBook.id, details);
      setNotice("Perubahan buku berhasil disimpan.");
    } else {
      addBook(details);
      setNotice("Buku berhasil ditambahkan ke rak.");
    }
    setEditingBook(null);
  };

  const handleDelete = (id) => {
    deleteBook(id);
    if (editingBook?.id === id) setEditingBook(null);
    setNotice("Buku sudah dihapus dari rak.");
  };

  const handleEdit = (book) => {
    setEditingBook(book);
    setNotice("");
    window.scrollTo({ top: 0, behavior: "smooth" });
  };

  const handleCancel = () => {
    setEditingBook(null);
    setNotice("");
  };

  return (
    <>
      <section className="welcome-section">
        <div className="welcome-copy">
          <p className="eyebrow">RAK BUKU PRIBADI</p>
          <h1>Simpan cerita,<br /><span>catat progres.</span></h1>
          <p className="welcome-description">Tempat kecil untuk buku yang sudah kamu punya, sedang dibaca, atau ingin dibeli.</p>
        </div>
        <div className="welcome-aside" aria-label="Ringkasan koleksi">
          <span className="aside-number">{stats.total.toString().padStart(2, "0")}</span>
          <span className="aside-label">buku di rakmu</span>
          <span className="aside-decoration" aria-hidden="true">✳</span>
        </div>
      </section>

      <section className="collection-summary" aria-label="Ringkasan status buku">
        <div className="summary-intro"><span className="summary-icon" aria-hidden="true">▤</span><span>Catatan koleksi</span></div>
        <div className="summary-stat"><strong>{stats.owned}</strong><span>Dimiliki</span></div>
        <div className="summary-stat"><strong>{stats.reading}</strong><span>Sedang dibaca</span></div>
        <div className="summary-stat"><strong>{stats.wishlist}</strong><span>Ingin dibeli</span></div>
      </section>

      <BookFilter
        status={filter}
        search={search}
        onStatusChange={setFilter}
        onSearchChange={setSearch}
      />

      {notice && <p className="notice-message" role="status">{notice}</p>}

      <div className="library-layout">
        <section className="collection-section" aria-labelledby="collection-title">
          <div className="section-heading">
            <div>
              <p className="eyebrow">PILIHANMU</p>
              <h2 id="collection-title">Koleksi buku <span className="count-badge">{visibleBooks.length}</span></h2>
            </div>
            {search && <span className="search-note">Hasil untuk “{search}”</span>}
          </div>
          <BookList books={visibleBooks} onEdit={handleEdit} onDelete={handleDelete} />
        </section>

        <aside className="form-panel" aria-label="Form buku">
          <BookForm book={editingBook} onSave={handleSave} onCancel={handleCancel} />
          <div className="form-footnote"><span aria-hidden="true">⌑</span> Perubahan disimpan otomatis di perangkat ini.</div>
        </aside>
      </div>
    </>
  );
}

Home.propTypes = {};
