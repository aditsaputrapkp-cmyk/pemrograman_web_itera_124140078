const API_BASE_URL = 'http://localhost:6543/api/v1';

/**
 * Extract a readable message from a failed response.
 * Marshmallow validation errors arrive as { errors: { field: [msg] } }.
 */
async function parseErrorMessage(response, fallback) {
  try {
    const errorData = await response.json();
    if (errorData && errorData.errors) {
      return JSON.stringify(errorData.errors);
    }
    if (errorData && errorData.error) {
      return `${errorData.error} (HTTP ${response.status})`;
    }
  } catch {
    // Fallback when server returns non-JSON error (e.g. HTML 500)
  }
  return `${fallback} (HTTP ${response.status})`;
}

async function request(path, options = {}) {
  const response = await fetch(`${API_BASE_URL}${path}`, options);
  return response;
}

export const productApi = {
  async getAll(categoryId = null) {
    const query =
      categoryId !== null && categoryId !== undefined
        ? `?category_id=${encodeURIComponent(categoryId)}`
        : '';
    const response = await request(`/products${query}`);
    if (!response.ok) {
      throw new Error(`Failed to fetch products (HTTP ${response.status})`);
    }
    return response.json();
  },

  async getById(id) {
    const response = await request(`/products/${id}`);
    if (!response.ok) {
      throw new Error(
        `Failed to fetch product with id ${id} (HTTP ${response.status})`
      );
    }
    return response.json();
  },

  async create(product) {
    const response = await request('/products', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(product),
    });

    if (!response.ok) {
      throw new Error(await parseErrorMessage(response, 'Failed to create product'));
    }
    return response.json();
  },

  async update(id, productUpdate) {
    const response = await request(`/products/${id}`, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(productUpdate),
    });

    if (!response.ok) {
      throw new Error(await parseErrorMessage(response, 'Failed to update product'));
    }
    return response.json();
  },

  async delete(id) {
    const response = await request(`/products/${id}`, { method: 'DELETE' });
    if (!response.ok) {
      throw new Error(
        `Failed to delete product with id ${id} (HTTP ${response.status})`
      );
    }
  },
};

export const categoryApi = {
  async getAll() {
    const response = await request('/categories');
    if (!response.ok) {
      throw new Error(`Failed to fetch categories (HTTP ${response.status})`);
    }
    return response.json();
  },

  async getById(id) {
    const response = await request(`/categories/${id}`);
    if (!response.ok) {
      throw new Error(
        `Failed to fetch category with id ${id} (HTTP ${response.status})`
      );
    }
    return response.json();
  },

  async create(category) {
    const response = await request('/categories', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(category),
    });

    if (!response.ok) {
      throw new Error(await parseErrorMessage(response, 'Failed to create category'));
    }
    return response.json();
  },

  async update(id, categoryUpdate) {
    const response = await request(`/categories/${id}`, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(categoryUpdate),
    });

    if (!response.ok) {
      throw new Error(await parseErrorMessage(response, 'Failed to update category'));
    }
    return response.json();
  },

  async delete(id) {
    const response = await request(`/categories/${id}`, { method: 'DELETE' });
    if (!response.ok) {
      throw new Error(
        `Failed to delete category with id ${id} (HTTP ${response.status})`
      );
    }
  },
};
