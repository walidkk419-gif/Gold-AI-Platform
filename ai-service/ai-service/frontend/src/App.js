import React, { useEffect, useState } from "react";
import { MapContainer, TileLayer, Marker, Popup } from "react-leaflet";
import "leaflet/dist/leaflet.css";

function App() {
  const [points, setPoints] = useState([]);

  useEffect(() => {
    fetch("http://localhost:8080/points")
      .then(res => res.json())
      .then(data => setPoints(data));
  }, []);

  return (
    <MapContainer center={[22.8, 5.3]} zoom={7} style={{ height: "100vh", width: "100%" }}>
      <TileLayer url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png" />
      {points.map((p, idx) => (
        <Marker key={idx} position={[p.lat, p.lon]}>
          <Popup>🔥 احتمال الذهب: {p.score}</Popup>
        </Marker>
      ))}
    </MapContainer>
  );
}

export default App;
