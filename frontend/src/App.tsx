import { useEffect, useRef, useState } from "react";
import "./App.css";

type Product = {
  id: number;
  name: string;
  category: string;
  price: string;
  sustainability_score: number;
};

type SubstitutionResponse = {
  original_product: Product;
  substitutions: Product[];
};

function scoreColor(score: number) {
  if (score >= 70) return "#2ecc71"; // verde
  if (score >= 40) return "#f1c40f"; // amarillo
  return "#e74c3c"; // rojo
}

function scoreLabel(score: number) {
  if (score >= 70) return "Sustentable";
  if (score >= 40) return "Mejorable";
  return "Alto impacto";
}


function App() {
  const [products, setProducts] = useState<Product[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const [selected, setSelected] = useState<SubstitutionResponse | null>(null);
  const [loadingSubs, setLoadingSubs] = useState(false);
  const [optimized, setOptimized] = useState(false);
  const substitutionsRef = useRef<HTMLDivElement | null>(null);




  useEffect(() => {
    fetch("http://127.0.0.1:8000/api/products/")
      .then((res) => {
        if (!res.ok) throw new Error("Error al cargar productos");
        return res.json();
      })
      .then(setProducts)
      .catch((err) => setError(err.message))
      .finally(() => setLoading(false));
  }, []);

  const optimizeList = () => {
  const ids = products.map((p) => p.id);

  setLoading(true);

  fetch("http://127.0.0.1:8000/api/optimize/", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ products: ids }),
  })
    .then((res) => {
      if (!res.ok) {
        throw new Error("Error al optimizar la lista");
      }
      return res.json();
    })
    .then((data) => {
      setProducts(data.optimized_products);
      setOptimized(true);
      setLoading(false);
    })
    .catch((err) => {
      setError(err.message);
      setLoading(false);
    });
};


  const loadSubstitutions = (productId: number) => {
  setLoadingSubs(true);

  fetch(`http://127.0.0.1:8000/api/substitutions/${productId}/`)
    .then((res) => res.json())
    .then((data) => {
      setSelected(data);

      setTimeout(() => {
        substitutionsRef.current?.scrollIntoView({
          behavior: "smooth",
          block: "start",
        });
      }, 100);
    })
    .finally(() => setLoadingSubs(false));
};


  if (loading) return <p>Cargando productos...</p>;
  if (error) return <p>Error: {error}</p>;

  return (
    <div className="container">
      <h1 className="title">Liquiverde 🌱</h1>
      <p className="subtitle">Optimización de productos sustentables</p>
          
      <button
        onClick={optimizeList}
        disabled={optimized}
        className="optimize-btn"
      >
        {optimized ? "Lista optimizada ✅" : "Optimizar lista 🌱"}
      </button>

      {loadingSubs && <p>Cargando sustituciones...</p>}

      {selected && (
      <div ref={substitutionsRef} className="substitutions">

          <h2>
            🌱 Alternativas más sustentables para{" "}
            <span style={{ color: "#2ecc71" }}>
              {selected.original_product.name}
           </span>
         </h2>

          {selected.substitutions.length === 0 ? (
            <p>No se encontraron sustituciones más sustentables.</p>
          ) : (
            
            <ul>
              {selected.substitutions.map((sub) => (
                <li key={sub.id}>
                  <strong>{sub.name}</strong>
                  <span
                    style={{
                      marginLeft: "0.5rem",
                      color: scoreColor(sub.sustainability_score),
                      fontWeight: "bold",
                    }}
                >
                    🌿 {sub.sustainability_score.toFixed(2)}
                  </span>
                </li>

              ))}
            </ul>
          )}
        </div>
      )}


      <div className="grid">
        {products.map((product) => (
          <div
            key={product.id}
            className="card"
            style={{
              borderColor: scoreColor(product.sustainability_score),
            }}
          >

            <span
              className="badge"
              style={{ backgroundColor: scoreColor(product.sustainability_score) }}
            >
              {scoreLabel(product.sustainability_score)}
            </span>
  
            <h3>{product.name}</h3>
            <p>{product.category}</p>
            <p>${product.price}</p>

            <p
              className="score"
              style={{ color: scoreColor(product.sustainability_score) }}
            >
              🌿 Score: {product.sustainability_score.toFixed(2)}
            </p>

            <button
              className={
                selected?.original_product.id === product.id
                  ? "btn active"
                  : "btn"
              }
              onClick={() => loadSubstitutions(product.id)}
              disabled={product.sustainability_score >= 80}
            >
  {product.sustainability_score >= 80
    ? "Sin alternativas"
    : selected?.original_product.id === product.id
    ? "Viendo sustituciones"
    : "Ver sustituciones"}
           </button>


          </div>
        ))}
      </div>

    </div>
  );
}

export default App;
