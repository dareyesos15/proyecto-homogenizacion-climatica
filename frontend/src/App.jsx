import React, { useState } from 'react';
import FileUpload from './components/FileUpload';
import DataTable from './components/DataTable';
import TemperatureChart from './components/TemperatureChart';
import History from './components/History';
import { homogenizeData } from './services/api';
import './App.css';

function App() {
  const [originalData, setOriginalData] = useState([]);
  const [homogenizedData, setHomogenizedData] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleDataLoaded = async (data) => {
    setOriginalData(data);
    setLoading(true);
    setError(null);

    try {
      const result = await homogenizeData(data);
      setHomogenizedData(result);
    } catch (err) {
      setError('Error al procesar los datos: ' + err.message);
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="App">
      <header className="App-header">
        <h1>Sistema de Homogenización Climática</h1>
        <p className="subtitle">Transformación de datos a intervalos cincominutales</p>
      </header>

      <main className="App-main">
        <section className="upload-section">
          <FileUpload onDataLoaded={handleDataLoaded} />
          {loading && <p className="loading">Procesando datos...</p>}
          {error && <p className="error">Error: {error}</p>}
        </section>

        {homogenizedData.length > 0 && (
          <>
            <section className="chart-section">
              <h2>Gráfica de Temperatura</h2>
              <TemperatureChart
                originalData={originalData}
                homogenizedData={homogenizedData}
              />
            </section>

            <section className="table-section">
              <h2>Tabla Comparativa</h2>
              <DataTable
                originalData={originalData}
                homogenizedData={homogenizedData}
              />
            </section>
          </>
        )}

        <History />
      </main>

      <footer className="App-footer">
        <p>Sistema de Homogenización Climática - SIMAC 2025</p>
      </footer>
    </div>
  );
}

export default App;
