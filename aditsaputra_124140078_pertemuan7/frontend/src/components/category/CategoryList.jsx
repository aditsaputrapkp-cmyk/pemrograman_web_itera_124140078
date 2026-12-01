import React from 'react';
import { Link } from 'react-router-dom';

const CategoryItem = ({ category, onDelete }) => {
  return (
    <tr>
      <td className="py-4 px-4">
        <Link
          to={`/categories/${category.id}`}
          className="text-blue-600 hover:text-blue-800 font-medium"
        >
          {category.name}
        </Link>
      </td>
      <td className="py-4 px-4">{category.description || '-'}</td>
      <td className="py-4 px-4">
        <span
          className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${
            category.is_active
              ? 'bg-green-100 text-green-800'
              : 'bg-red-100 text-red-800'
          }`}
        >
          {category.is_active ? 'Active' : 'Inactive'}
        </span>
      </td>
      <td className="py-4 px-4 text-right space-x-2">
        <Link
          to={`/categories/${category.id}/edit`}
          className="text-blue-600 hover:text-blue-800"
        >
          Edit
        </Link>
        <button onClick={onDelete} className="text-red-600 hover:text-red-800">
          Delete
        </button>
      </td>
    </tr>
  );
};

const CategoryList = ({ categories, onDelete }) => {
  return (
    <div className="bg-white shadow-md rounded-lg overflow-x-auto">
      <table className="min-w-full">
        <thead className="bg-gray-100">
          <tr>
            {['Name', 'Description', 'Status'].map((header) => (
              <th
                key={header}
                className="py-3 px-4 text-left text-xs font-medium text-gray-500 uppercase tracking-wider"
              >
                {header}
              </th>
            ))}
            <th className="py-3 px-4 text-right text-xs font-medium text-gray-500 uppercase tracking-wider">
              Actions
            </th>
          </tr>
        </thead>
        <tbody className="divide-y divide-gray-200">
          {categories.map((category) => (
            <CategoryItem
              key={category.id}
              category={category}
              onDelete={() => onDelete(category.id)}
            />
          ))}
        </tbody>
      </table>
    </div>
  );
};

export default CategoryList;
