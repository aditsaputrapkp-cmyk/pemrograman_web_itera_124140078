import React from 'react';
import {
  BrowserRouter as Router,
  Routes,
  Route,
  Navigate,
  NavLink,
} from 'react-router-dom';
import ProductListPage from './pages/ProductListPage';
import ProductDetailPage from './pages/ProductDetailPage';
import ProductFormPage from './pages/ProductFormPage';
import CategoryListPage from './pages/CategoryListPage';
import CategoryDetailPage from './pages/CategoryDetailPage';
import CategoryFormPage from './pages/CategoryFormPage';

const navLinkClass = ({ isActive }) =>
  `px-3 py-2 rounded text-sm font-medium ${
    isActive ? 'bg-blue-500 text-white' : 'text-gray-700 hover:bg-gray-200'
  }`;

const App = () => {
  return (
    <Router>
      <div className="min-h-screen bg-gray-100">
        <header className="bg-white shadow">
          <div className="container mx-auto px-4 py-4 flex flex-wrap items-center justify-between gap-3">
            <h1 className="text-xl font-semibold text-gray-900">
              Catalog Management
            </h1>
            <nav className="flex gap-2">
              <NavLink to="/products" className={navLinkClass}>
                Products
              </NavLink>
              <NavLink to="/categories" className={navLinkClass}>
                Categories
              </NavLink>
            </nav>
          </div>
        </header>
        <main className="container mx-auto py-6">
          <Routes>
            <Route path="/" element={<Navigate to="/products" replace />} />

            <Route path="/products" element={<ProductListPage />} />
            <Route path="/products/new" element={<ProductFormPage />} />
            <Route path="/products/:id" element={<ProductDetailPage />} />
            <Route path="/products/:id/edit" element={<ProductFormPage />} />

            <Route path="/categories" element={<CategoryListPage />} />
            <Route path="/categories/new" element={<CategoryFormPage />} />
            <Route path="/categories/:id" element={<CategoryDetailPage />} />
            <Route path="/categories/:id/edit" element={<CategoryFormPage />} />

            <Route
              path="*"
              element={
                <div className="text-center p-4 text-gray-600">Page not found</div>
              }
            />
          </Routes>
        </main>
      </div>
    </Router>
  );
};

export default App;
