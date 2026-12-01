import React, { useEffect, useState } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { categoryApi, productApi } from '../api/productApi';

const CategoryDetailPage = () => {
  const { id } = useParams();
  const navigate = useNavigate();
  const [category, setCategory] = useState(null);
  const [products, setProducts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchData = async () => {
      if (!id) return;
      try {
        const [categoryData, productsData] = await Promise.all([
          categoryApi.getById(parseInt(id, 10)),
          productApi.getAll(parseInt(id, 10)),
        ]);
        setCategory(categoryData);
        setProducts(productsData);
      } catch (err) {
        setError(err instanceof Error ? err.message : 'Failed to load category');
      } finally {
        setLoading(false);
      }
    };

    fetchData();
  }, [id]);

  const handleDelete = async () => {
    if (!category) return;
    if (!window.confirm('Are you sure you want to delete this category?')) return;

    try {
      await categoryApi.delete(category.id);
      navigate('/categories');
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to delete category');
    }
  };

  if (loading) return <div className="text-center p-4">Loading...</div>;
  if (error) return <div className="text-red-500 p-4">{error}</div>;
  if (!category) return <div className="text-center p-4">Category not found</div>;

  return (
    <div className="container mx-auto p-4">
      <div className="bg-white shadow-md rounded-lg p-6 mb-6">
        <h1 className="text-2xl font-bold mb-4">{category.name}</h1>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mb-6">
          <div className="md:col-span-2">
            <p className="text-sm text-gray-500">Description</p>
            <p>{category.description || 'No description available'}</p>
          </div>
          <div>
            <p className="text-sm text-gray-500">Status</p>
            <p>{category.is_active ? 'Active' : 'Inactive'}</p>
          </div>
          <div>
            <p className="text-sm text-gray-500">Created</p>
            <p>{new Date(category.created_at).toLocaleDateString('id-ID')}</p>
          </div>
        </div>

        <div className="flex flex-wrap gap-3">
          <button
            onClick={() => navigate(`/categories/${category.id}/edit`)}
            className="bg-blue-500 hover:bg-blue-600 text-white px-4 py-2 rounded"
          >
            Edit
          </button>
          <button
            onClick={handleDelete}
            className="bg-red-500 hover:bg-red-600 text-white px-4 py-2 rounded"
          >
            Delete
          </button>
          <button
            onClick={() => navigate('/categories')}
            className="bg-gray-300 hover:bg-gray-400 text-gray-800 px-4 py-2 rounded"
          >
            Back to List
          </button>
        </div>
      </div>

      <h2 className="text-lg font-semibold mb-3">
        Products in this category ({products.length})
      </h2>
      {products.length === 0 ? (
        <p className="text-gray-500">No products in this category.</p>
      ) : (
        <div className="bg-white shadow-md rounded-lg overflow-x-auto">
          <table className="min-w-full">
            <thead className="bg-gray-100">
              <tr>
                {['Name', 'SKU', 'Price', 'Stock'].map((header) => (
                  <th
                    key={header}
                    className="py-3 px-4 text-left text-xs font-medium text-gray-500 uppercase tracking-wider"
                  >
                    {header}
                  </th>
                ))}
              </tr>
            </thead>
            <tbody className="divide-y divide-gray-200">
              {products.map((product) => (
                <tr key={product.id}>
                  <td className="py-3 px-4">{product.name}</td>
                  <td className="py-3 px-4">{product.sku}</td>
                  <td className="py-3 px-4">
                    Rp {Number(product.price).toLocaleString('id-ID')}
                  </td>
                  <td className="py-3 px-4">{Number(product.stock ?? 0)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
};

export default CategoryDetailPage;
