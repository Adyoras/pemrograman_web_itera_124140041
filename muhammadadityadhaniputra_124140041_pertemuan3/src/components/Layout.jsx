import PropTypes from "prop-types";
import { NavLink } from "react-router-dom";

export default function Layout({ children }) {
  return (
    <div className="app-shell">
      <header className="site-header">
        <NavLink className="brand" to="/" aria-label="Rak Cerita, beranda">
          <span className="brand-mark" aria-hidden="true">rc</span>
          <span className="brand-name">rak<span>cerita</span></span>
        </NavLink>
        <nav className="main-nav" aria-label="Navigasi utama">
          <NavLink to="/" end className={({ isActive }) => isActive ? "nav-link active" : "nav-link"}>
            Koleksi
          </NavLink>
          <NavLink to="/stats" className={({ isActive }) => isActive ? "nav-link active" : "nav-link"}>
            Statistik
          </NavLink>
        </nav>
        <span className="header-note"><span className="header-dot"></span> Ruang baca pribadi</span>
      </header>
      <main className="main-content">{children}</main>
      <footer className="site-footer">
        <span>Rak Cerita <span className="footer-separator">·</span> Manajemen Buku Pribadi</span>
        <span>Satu halaman lagi, satu dunia baru</span>
      </footer>
    </div>
  );
}

Layout.propTypes = {
  children: PropTypes.node.isRequired,
};
