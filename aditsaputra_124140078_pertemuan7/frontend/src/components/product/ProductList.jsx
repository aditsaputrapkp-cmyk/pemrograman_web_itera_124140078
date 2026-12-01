import React from 'react';
import ProductItem from './ProductItem';

const HEADERS = ['Name', 'SKU', 'Category', 'Price', 'Stock', 'Status'];

const ProductList = ({ products, onDelete }) => {
  return (
    <div className="bg-white shadow-md rounded-lg overflow-x-auto">
      <table className="min-w-full">
        <thead className="bg-gray-100">
          <tr>
            {HEADERS.map((header) => (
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
          {products.map((product) => (
            <ProductItem
              key={product.id}
              product={product}
              onDelete={() => onDelete(product.id)}
            />
          ))}
        </tbody>
      </table>
    </div>
  );
};

export default ProductList;
