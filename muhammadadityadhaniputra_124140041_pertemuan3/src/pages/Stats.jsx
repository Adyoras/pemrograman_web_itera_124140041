import { useEffect } from "react";

import { useBooks } from "../context/BookContext.jsx";
import useBookStats from "../hooks/useBookStats.js";
import { BOOK_STATUSES } from "../constants.js";

export default function Stats() {
  const { books } = useBooks();
  const stats = useBookStats(books);

  useEffect(() => {
    document.title = "Statistik — Rak Cerita";
  }, []);

  return (
    <section className="stats-page">
      <div className="page-title-block">
        <p className="eyebrow">LIHAT LAGI PERJALANANMU</p>
        <h1>Statistik rak</h1>
        <p>Ringkasan sederhana tentang koleksi buku yang sudah kamu catat.</p>
      </div>

      <div className="stats-overview">
        <article className="stat-feature">
          <span className="eyebrow">TOTAL KOLEKSI</span>
          <strong>{stats.total}</strong>
          <span>buku dalam daftar</span>
          <span className="stat-decoration" aria-hidden="true">▤</span>
        </article>
        <div className="stat-cards">
          {BOOK_STATUSES.map(({ value, label }) => (
            <article className={`stat-card stat-${value}`} key={value}>
              <span className={`status-tag status-${value}`}>{label}</span>
              <strong>{stats[value]}</strong>
              <span>buku</span>
            </article>
          ))}
        </div>
      </div>

      <section className="progress-panel" aria-labelledby="progress-title">
        <div className="section-heading">
          <div>
            <p className="eyebrow">KONDISI RAK</p>
            <h2 id="progress-title">Status bacaan</h2>
          </div>
          <span className="count-badge">{stats.total} buku</span>
        </div>
        {BOOK_STATUSES.map(({ value, label }) => {
          const percent = stats.total ? Math.round((stats[value] / stats.total) * 100) : 0;
          return (
            <div className="progress-row" key={value}>
              <div className="progress-label"><span>{label}</span><span>{stats[value]} <small>· {percent}%</small></span></div>
              <div className="progress-track" role="progressbar" aria-label={label} aria-valuenow={percent} aria-valuemin="0" aria-valuemax="100">
                <span className={`progress-fill fill-${value}`} style={{ width: `${percent}%` }}></span>
              </div>
            </div>
          );
        })}
        {stats.total === 0 && <p className="stats-empty">Tambahkan buku di halaman Koleksi untuk mulai melihat statistik.</p>}
      </section>
    </section>
  );
}

Stats.propTypes = {};
