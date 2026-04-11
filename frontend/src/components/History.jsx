import React, { useState, useEffect } from 'react';
import { getHistory } from '../services/api';
import '../styles/History.css';

const History = () => {
  const [historyData, setHistoryData] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [limit, setLimit] = useState(10);

  useEffect(() => {
    fetchHistory();
  }, [limit]);

  const fetchHistory = async () => {
    setLoading(true);
    setError(null);
    try {
      const response = await getHistory(limit);
      setHistoryData(response.history || []);
    } catch (err) {
      setError('Error al obtener el historial: ' + err.message);
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <section className="history-section">
      <div className="history-header">
        <h2>📜 Historial de Cálculos</h2>
        <div className="history-controls">
          <label htmlFor="limit-select">Mostrar últimos:</label>
          <select
            id="limit-select"
            value={limit}
            onChange={(e) => setLimit(parseInt(e.target.value))}
            className="limit-select"
          >
            <option value={5}>5 registros</option>
            <option value={10}>10 registros</option>
            <option value={20}>20 registros</option>
            <option value={50}>50 registros</option>
          </select>
          <button onClick={fetchHistory} className="refresh-btn">
            🔄 Actualizar
          </button>
        </div>
      </div>

      {loading && <p className="loading">⏳ Cargando historial...</p>}
      {error && <p className="error">❌ {error}</p>}

      {historyData.length === 0 && !loading && (
        <p className="no-data">No hay datos en el historial</p>
      )}

      {historyData.length > 0 && (
        <div className="history-list">
          {historyData.map((item, idx) => (
            <div key={idx} className="history-item">
              <div className="item-header">
                <span className="item-timestamp">
                  📅 {new Date(item.timestamp).toLocaleString()}
                </span>
                <span className="item-stats">
                  Entrada: {item.input_count} | Salida: {item.output_count}
                </span>
              </div>
              <div className="item-preview">
                <p className="preview-label">Vista previa de datos:</p>
                <div className="preview-table">
                  <table>
                    <thead>
                      <tr>
                        <th>Fecha</th>
                        <th>Hora</th>
                        <th>Temp</th>
                        <th>Vel. Viento</th>
                        <th>Dirección</th>
                      </tr>
                    </thead>
                    <tbody>
                      {item.data.slice(0, 3).map((point, pidx) => (
                        <tr key={pidx}>
                          <td>{point.Fecha}</td>
                          <td>{point.Hora}</td>
                          <td>{formatValue(point.temp)}</td>
                          <td>{formatValue(point.vel_viento)}</td>
                          <td>{point.dir_viento}</td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                  {item.data.length > 3 && (
                    <p className="more-rows">... y {item.data.length - 3} registros más</p>
                  )}
                </div>
              </div>
            </div>
          ))}
        </div>
      )}
    </section>
  );
};

const formatValue = (value) => {
  if (value === 'ND' || value === 'N/A') {
    return <span className="nd-badge">{value}</span>;
  }
  if (typeof value === 'number') {
    return value.toFixed(2);
  }
  if (typeof value === 'string') {
    const num = parseFloat(value);
    if (!isNaN(num)) {
      return num.toFixed(2);
    }
  }
  return value;
};

export default History;
