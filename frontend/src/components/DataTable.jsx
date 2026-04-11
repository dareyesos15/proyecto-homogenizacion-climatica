import React, { useMemo } from 'react';
import '../styles/DataTable.css';

const DataTable = ({ originalData, homogenizedData }) => {
  // Combinar datos originales y homogenizados para la tabla comparativa
  const tableData = useMemo(() => {
    // Tomar todos los registros homogenizados para mostrar la serie completa
    return homogenizedData.map(homRow => {
      const origRow = originalData.find(
        d => d.Fecha === homRow.Fecha && d.Hora === homRow.Hora
      );

      return {
        Fecha: homRow.Fecha,
        Hora: homRow.Hora,
        // Temperatura
        temp_original: origRow?.temp || 'N/A',
        temp_homogenizado: homRow.temp,
        // Velocidad del viento
        vel_viento_original: origRow?.vel_viento || 'N/A',
        vel_viento_homogenizado: homRow.vel_viento,
        // Dirección del viento
        dir_viento_original: origRow?.dir_viento || 'N/A',
        dir_viento_homogenizado: homRow.dir_viento,
        // Presión
        presion_original: origRow?.presion || 'N/A',
        presion_homogenizado: homRow.presion,
        // Humedad
        humedad_original: origRow?.humedad || 'N/A',
        humedad_homogenizado: homRow.humedad,
        // PPT Cincominutal
        ppt_cincom_original: origRow?.ppt_cincom || 'N/A',
        ppt_cincom_homogenizado: homRow.ppt_cincom,
      };
    });
  }, [originalData, homogenizedData]);

  if (tableData.length === 0) {
    return <div className="data-table-empty">No hay datos para mostrar</div>;
  }

  return (
    <div className="data-table-container">
      <div className="table-wrapper">
        <table className="data-table">
          <thead>
            <tr>
              <th colSpan="2" className="header-section">Fecha y Hora</th>
              <th colSpan="2" className="header-section">Temperatura (°C)</th>
              <th colSpan="2" className="header-section">Vel. Viento (m/s)</th>
              <th colSpan="2" className="header-section">Dir. Viento</th>
              <th colSpan="2" className="header-section">Presión (mb)</th>
              <th colSpan="2" className="header-section">Humedad (%)</th>
              <th colSpan="2" className="header-section">PPT Cincominuto</th>
            </tr>
            <tr>
              <th>Fecha</th>
              <th>Hora</th>
              <th className="sub-header original">Original</th>
              <th className="sub-header homogenized">Homogenizado</th>
              <th className="sub-header original">Original</th>
              <th className="sub-header homogenized">Homogenizado</th>
              <th className="sub-header original">Original</th>
              <th className="sub-header homogenized">Homogenizado</th>
              <th className="sub-header original">Original</th>
              <th className="sub-header homogenized">Homogenizado</th>
              <th className="sub-header original">Original</th>
              <th className="sub-header homogenized">Homogenizado</th>
              <th className="sub-header original">Original</th>
              <th className="sub-header homogenized">Homogenizado</th>
            </tr>
          </thead>
          <tbody>
            {tableData.map((row, idx) => (
              <tr key={idx}>
                <td className="date-col">{row.Fecha}</td>
                <td className="time-col">{row.Hora}</td>
                
                {/* Temperatura */}
                <td className="cell original">
                  {formatValue(row.temp_original)}
                </td>
                <td className="cell homogenized">
                  {formatValue(row.temp_homogenizado)}
                </td>
                
                {/* Velocidad Viento */}
                <td className="cell original">
                  {formatValue(row.vel_viento_original)}
                </td>
                <td className="cell homogenized">
                  {formatValue(row.vel_viento_homogenizado)}
                </td>
                
                {/* Dirección Viento */}
                <td className="cell original">
                  {formatValue(row.dir_viento_original)}
                </td>
                <td className="cell homogenized">
                  {formatValue(row.dir_viento_homogenizado)}
                </td>
                
                {/* Presión */}
                <td className="cell original">
                  {formatValue(row.presion_original)}
                </td>
                <td className="cell homogenized">
                  {formatValue(row.presion_homogenizado)}
                </td>
                
                {/* Humedad */}
                <td className="cell original">
                  {formatValue(row.humedad_original)}
                </td>
                <td className="cell homogenized">
                  {formatValue(row.humedad_homogenizado)}
                </td>
                
                {/* PPT Cincominutal */}
                <td className="cell original">
                  {formatValue(row.ppt_cincom_original)}
                </td>
                <td className="cell homogenized">
                  {formatValue(row.ppt_cincom_homogenizado)}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
};

// Función auxiliar para formatear valores
const formatValue = (value) => {
  if (value === 'ND' || value === 'N/A') {
    return <span className="nd-value">{value}</span>;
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

export default DataTable;
