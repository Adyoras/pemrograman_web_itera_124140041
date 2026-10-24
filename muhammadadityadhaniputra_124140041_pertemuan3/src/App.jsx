
import { BrowserRouter, Route, Routes } from "react-router-dom";
import { BookProvider } from "./context/BookContext.jsx";
import Layout from "./components/Layout.jsx";
import Home from "./pages/Home.jsx";
import Stats from "./pages/Stats.jsx";
import NotFound from "./pages/NotFound.jsx";

export default function App() {
  return (
    <BrowserRouter>
      <BookProvider>
        <Layout>
          <Routes>
            <Route path="/" element={<Home />} />
            <Route path="/stats" element={<Stats />} />
            <Route path="*" element={<NotFound />} />
          </Routes>
        </Layout>
      </BookProvider>
    </BrowserRouter>
  );
}

App.propTypes = {};
