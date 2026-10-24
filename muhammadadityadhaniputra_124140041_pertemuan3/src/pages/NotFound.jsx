
import { Link } from "react-router-dom";

export default function NotFound() {
  return (
    <section className="not-found">
      <p className="eyebrow">HALAMAN TIDAK DITEMUKAN</p>
      <h1>Sepertinya halaman ini belum ada di rak.</h1>
      <Link className="button button-primary" to="/">Kembali ke koleksi</Link>
    </section>
  );
}

NotFound.propTypes = {};
