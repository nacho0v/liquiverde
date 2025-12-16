import { useEffect, useState } from "react";
import { getProducts } from "../services/api";

interface Product {
  id: number;
  name: string;
  category: string;
  price: string;
  sustainability_score: number;
}

export default function ProductList() {
  const [products, setProducts] = useState<Product[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    getProducts().then((data) => {
      setProducts(data);
      setLoading(false);
    });
  }, []);

  if (loading) return <p>Cargando productos...</p>;

  return (
    <div>
      <h2>Productos</h2>
      <ul>
        {products.map((product) => (
          <li key={product.id}>
            <strong>{product.name}</strong> – {product.category} – $
            {product.price}  
            <br />
            🌱 Sustainability score:{" "}
            {product.sustainability_score.toFixed(2)}
          </li>
        ))}
      </ul>
    </div>
  );
}
