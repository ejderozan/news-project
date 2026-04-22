import React, { useState, useEffect } from 'react';
import axios from 'axios';

function App() {
  const [haberler, setHaberler] = useState([]);

  useEffect(() => {
    // Django API'den verileri çekiyoruz
    axios.get('http://localhost:8000/api/haberler/')
      .then(response => {
        setHaberler(response.data);
      })
      .catch(error => {
        console.error("API bağlantı hatası:", error);
      });
  }, []);

  return (
    <div style={{ padding: '40px', backgroundColor: '#f4f7f6', minHeight: '100vh', fontFamily: 'sans-serif' }}>
      <h1 style={{ color: '#2c3e50', textAlign: 'center' }}>🚀 NewScout-EON</h1>
      <div style={{ maxWidth: '800px', margin: '0 auto', backgroundColor: '#fff', padding: '20px', borderRadius: '10px', boxShadow: '0 4px 6px rgba(0,0,0,0.1)' }}>
        <ul style={{ listStyleType: 'none', padding: 0 }}>
          {haberler.length > 0 ? (
            haberler.map(haber => (
              <li key={haber.id} style={{ borderBottom: '1px solid #eee', padding: '15px 0' }}>
                <a href={haber.link} target="_blank" rel="noreferrer" style={{ fontSize: '18px', fontWeight: 'bold', color: '#3498db', textDecoration: 'none' }}>
                  {haber.baslik}
                </a>
                <br />
                <small style={{ color: '#7f8c8d' }}>
                  Eklenme: {new Date(haber.eklenme_tarihi).toLocaleString('tr-TR')}
                </small>
              </li>
            ))
          ) : (
            <p style={{ textAlign: 'center' }}>Haberler yükleniyor veya henüz veri çekilmedi...</p>
          )}
        </ul>
      </div>
    </div>
  );
}

export default App;