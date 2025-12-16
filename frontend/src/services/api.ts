const API_BASE_URL = "http://127.0.0.1:8000/api";

export async function getProducts() {
  const response = await fetch(`${API_BASE_URL}/products/`);
  return response.json();
}

export async function optimizeProducts(productIds: number[]) {
  const response = await fetch(`${API_BASE_URL}/optimize/`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ products: productIds }),
  });

  return response.json();
}

export async function getSubstitutions(productId: number) {
  const response = await fetch(
    `${API_BASE_URL}/substitutions/${productId}/`
  );
  return response.json();
}
