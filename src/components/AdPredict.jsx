import { useState } from "react";
import "./AdPredict.css";

export default function AdPredict() {
  const [tv, setTv] = useState("");
  const [radio, setRadio] = useState("");
  const [newspaper, setNewspaper] = useState("");
  const [result, setResult] = useState(null);

  const predict = async () => {
    const res = await fetch("http://127.0.0.1:8000/predict", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        tv: Number(tv),
        radio: Number(radio),
        newspaper: Number(newspaper),
      }),
    });

    const data = await res.json();
    setResult(data.predicted_sales);
  };

  return (
    <div className="ad-container">
      <h2>Ad Sales Prediction</h2>

      <input placeholder="TV Budget" onChange={e => setTv(e.target.value)} />
      <input placeholder="Radio Budget" onChange={e => setRadio(e.target.value)} />
      <input placeholder="Newspaper Budget" onChange={e => setNewspaper(e.target.value)} />

      <button onClick={predict}>Predict</button>

      {result && (
        <div className="result">
          Predicted Sales: {result}
        </div>
      )}
    </div>
  );
}

