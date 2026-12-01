import React, { useEffect, useState } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { categoryApi, productApi } from '../api/productApi';

const EMPTY_FORM = {
  name: '',
  description: '',
  price: '',
  sku: '',
  stock: '',
  category_id: '',
  is_active: true,
};

const ProductFormPage = () => {
  const { id } = useParams();
  const navigate = useNavigate();
  const isEditMode = Boolean(id);

  const [formData, setFormData] = useState(EMPTY_FORM);
  const [categories, setCategories] = useState([]);
  const [loading, setLoading] = useState(isEditMode);
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState(null);
  const [validationErrors, setValidationErrors] = useState({});

  useEffect(() => {
    const fetchCategories = async () => {
      try {
        const data = await categoryApi.getAll();
        setCategories(data);
      } catch (err) {
        setError(err instanceof Error ? err.message : 'Failed to load categories');
      }
    };
    fetchCategories();
  }, []);

  useEffect(() => {
    const fetchProduct = async () => {
      if (!isEditMode || !id) return;
      try {
        const product = await productApi.getById(parseInt(id, 10));
        setFormData({
          name: product.name,
          description: product.description || '',
          price: String(product.price),
          sku: product.sku,
          stock: String(product.stock ?? 0),
          category_id: String(product.category_id),
          is_active: product.is_active,
        });
      } catch (err) {
        setError(err instanceof Error ? err.message : 'Failed to load product');
      } finally {
        setLoading(false);
      }
    };

    fetchProduct();
  }, [id, isEditMode]);

  const handleChange = (e) => {
    const { name, value, type, checked } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: type === 'checkbox' ? checked : value,
    }));

    if (validationErrors[name]) {
      setValidationErrors((prev) => ({ ...prev, [name]: '' }));
    }
  };

  const validate = () => {
    const errors = {};
    const numericPrice = parseFloat(formData.price);
    const numericStock = formData.stock === '' ? 0 : parseFloat(formData.stock);

    if (!formData.name) {
      errors.name = 'Name is required';
    } else if (formData.name.length < 2) {
      errors.name = 'Name must be at least 2 characters';
    } else if (formData.name.length > 100) {
      errors.name = 'Name must be at most 100 characters';
    }

    if (Number.isNaN(numericPrice) || numericPrice <= 0) {
      errors.price = 'Price must be greater than 0';
    }

    if (!isEditMode) {
      if (!formData.sku) {
        errors.sku = 'SKU is required';
      } else if (formData.sku.length < 5 || formData.sku.length > 50) {
        errors.sku = 'SKU must be between 5 and 50 characters';
      }
    }

    if (!isEditMode && !formData.category_id) {
      errors.category_id = 'Category is required';
    }

    if (Number.isNaN(numericStock) || numericStock < 0) {
      errors.stock = 'Stock cannot be negative';
    }

    if (formData.description && formData.description.length > 500) {
      errors.description = 'Description must be at most 500 characters';
    }

    setValidationErrors(errors);
    return Object.keys(errors).length === 0;
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!validate()) return;

    setSubmitting(true);
    setError(null);

    try {
      const payload = {
        name: formData.name,
        description: formData.description || null,
        price: parseFloat(formData.price),
        stock: formData.stock === '' ? 0 : parseFloat(formData.stock),
        is_active: formData.is_active,
      };

      if (isEditMode) {
        // sku and category_id are immutable after creation
        await productApi.update(parseInt(id, 10), payload);
      } else {
        await productApi.create({
          ...payload,
          sku: formData.sku,
          category_id: Number(formData.category_id),
        });
      }
      navigate('/products');
    } catch (err) {
      let errorMessage = 'An error occurred';
      if (err instanceof Error) {
        try {
          const parsedErrors = JSON.parse(err.message);
          if (typeof parsedErrors === 'object' && parsedErrors !== null) {
            const formattedErrors = Object.entries(parsedErrors).reduce(
              (acc, [key, messages]) => {
                acc[key] = Array.isArray(messages) ? messages[0] : messages;
                return acc;
              },
              {}
            );
            setValidationErrors(formattedErrors);
            errorMessage = 'Please fix the validation errors';
          } else {
            errorMessage = err.message;
          }
        } catch {
          errorMessage = err.message;
        }
      }
      setError(errorMessage);
    } finally {
      setSubmitting(false);
    }
  };

  if (loading) return <div className="text-center p-4">Loading...</div>;

  const inputClass = (field) =>
    `shadow appearance-none border rounded w-full py-2 px-3 text-gray-700 leading-tight focus:outline-none ${
      validationErrors[field] ? 'border-red-500' : ''
    }`;

  return (
    <div className="container mx-auto p-4">
      <h1 className="text-2xl font-bold mb-6">
        {isEditMode ? 'Edit' : 'Create'} Product
      </h1>

      {error && (
        <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded mb-4">
          {error}
        </div>
      )}

      <form onSubmit={handleSubmit} className="bg-white shadow-md rounded-lg p-6">
        <div className="mb-4">
          <label className="block text-gray-700 text-sm font-bold mb-2" htmlFor="name">
            Name*
          </label>
          <input
            id="name"
            name="name"
            type="text"
            value={formData.name}
            onChange={handleChange}
            className={inputClass('name')}
          />
          {validationErrors.name && (
            <p className="text-red-500 text-xs italic mt-1">{validationErrors.name}</p>
          )}
        </div>

        <div className="mb-4">
          <label
            className="block text-gray-700 text-sm font-bold mb-2"
            htmlFor="description"
          >
            Description
          </label>
          <textarea
            id="description"
            name="description"
            value={formData.description}
            onChange={handleChange}
            rows={3}
            className={inputClass('description')}
          />
          {validationErrors.description && (
            <p className="text-red-500 text-xs italic mt-1">
              {validationErrors.description}
            </p>
          )}
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div className="mb-4">
            <label className="block text-gray-700 text-sm font-bold mb-2" htmlFor="price">
              Price*
            </label>
            <input
              id="price"
              name="price"
              type="number"
              step="0.01"
              min="0.01"
              value={formData.price}
              onChange={handleChange}
              className={inputClass('price')}
            />
            {validationErrors.price && (
              <p className="text-red-500 text-xs italic mt-1">{validationErrors.price}</p>
            )}
          </div>

          <div className="mb-4">
            <label className="block text-gray-700 text-sm font-bold mb-2" htmlFor="stock">
              Stock
            </label>
            <input
              id="stock"
              name="stock"
              type="number"
              step="1"
              min="0"
              value={formData.stock}
              onChange={handleChange}
              className={inputClass('stock')}
            />
            {validationErrors.stock && (
              <p className="text-red-500 text-xs italic mt-1">{validationErrors.stock}</p>
            )}
          </div>
        </div>

        {!isEditMode && (
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div className="mb-4">
              <label className="block text-gray-700 text-sm font-bold mb-2" htmlFor="sku">
                SKU*
              </label>
              <input
                id="sku"
                name="sku"
                type="text"
                value={formData.sku}
                onChange={handleChange}
                className={inputClass('sku')}
              />
              {validationErrors.sku && (
                <p className="text-red-500 text-xs italic mt-1">{validationErrors.sku}</p>
              )}
            </div>

            <div className="mb-4">
              <label
                className="block text-gray-700 text-sm font-bold mb-2"
                htmlFor="category_id"
              >
                Category*
              </label>
              <select
                id="category_id"
                name="category_id"
                value={formData.category_id}
                onChange={handleChange}
                className={inputClass('category_id')}
              >
                <option value="">-- Select category --</option>
                {categories.map((category) => (
                  <option key={category.id} value={category.id}>
                    {category.name}
                  </option>
                ))}
              </select>
              {validationErrors.category_id && (
                <p className="text-red-500 text-xs italic mt-1">
                  {validationErrors.category_id}
                </p>
              )}
            </div>
          </div>
        )}

        {isEditMode && (
          <p className="mb-4 text-xs text-gray-500">
            SKU dan kategori tidak dapat diubah setelah produk dibuat.
          </p>
        )}

        <div className="mb-6">
          <label className="flex items-center">
            <input
              id="is_active"
              name="is_active"
              type="checkbox"
              checked={formData.is_active}
              onChange={handleChange}
              className="mr-2"
            />
            <span className="text-gray-700 text-sm font-bold">Active</span>
          </label>
        </div>

        <div className="flex items-center justify-between">
          <button
            type="submit"
            disabled={submitting}
            className={`bg-blue-500 hover:bg-blue-600 text-white font-bold py-2 px-4 rounded ${
              submitting ? 'opacity-50 cursor-not-allowed' : ''
            }`}
          >
            {submitting ? 'Saving...' : isEditMode ? 'Update' : 'Create'}
          </button>
          <button
            type="button"
            onClick={() => navigate('/products')}
            className="bg-gray-300 hover:bg-gray-400 text-gray-800 font-bold py-2 px-4 rounded"
          >
            Cancel
          </button>
        </div>
      </form>
    </div>
  );
};

export default ProductFormPage;
