import { useEffect, useState } from "react";

function App() {
  const [photos, setPhotos] = useState([]);

  useEffect(() => {
  fetch("/api/images")
  .then(res => res.json())
  .then(data => {
  console.log("images:", data);
  setPhotos(data);
  })
  .catch(err => console.error("Помилка fetch:", err));
}, []);

  return (
    <div style={{ display: "grid", gridTemplateColumns: "repeat(4, 1fr)", gap: "10px" }}>
      {photos.map(photo => (
        <img
          key={photo.id}
          src={photo.url}
          alt=""
          style={{ width: "100%" }}
        />
      ))}
    </div>
  );
}

export default App;