import React, { useMemo } from 'react';
import '../styles/DataTable.css';

const DataTable = ({ originalData = [], homogenizedData = [] }) => {
  // Variables a mostrar en la tabla
  const variables = [
    'temp',
    'vel_viento',
    'dir_viento',
    'dir_rosa',
    'presión',
    'humedad',
    'ppt_cincom',
    'rad_solar',
    'evt_cincom'
  ];

  // Etiquetas amigables para las variables
  const labels = {
    temp: 'Temperatura (°C)',
    vel_viento: 'Vel. Viento (m/s)',
    dir_viento: 'Dir. Viento (°)',
    dir_rosa: 'Dir. Rosa',
    presión: 'Presión (hPa)',
    humedad: 'Humedad (%)',
    ppt_cincom: 'Precipitación',
    rad_solar: 'Radiación Solar',
    evt_cincom: 'Evapotranspiración'
  };

  // Combinar datos originales y homogenizados por fecha y hora
  const mergedData = useMemo(() => {
    return homogenizedData.map((homog, index) => ({
      homogenized: homog,
      original: originalData[index] || {}
    }));
  }, [originalData, homogenizedData]);

  // Obtener valor seguro de un objeto (soporta múltiples casos de nombres de campo)
  const getValue = (obj, key, defaultValue = 'ND') => {
    if (!obj) return defaultValue;
    
    // Intentar múltiples variaciones del nombre de la clave
    const variations = [
      key,
      key.charAt(0).toUpperCase() + key.slice(1),
    ];
    
    for (let variation of variations) {
      const value = obj[variation];
      if (value !== null && value !== undefined) {
        return formatValue(value);
      }
    }
    
    return defaultValue;
  };

  // Formatear valor numérico
  const formatValue = (value) => {
    if (value === null || value === undefined) return 'ND';
    if (typeof value === 'number') {
      // Redondear a 2 decimales pero mantener la precisión
      return parseFloat(value.toFixed(2));
    }
    return value;
  };

  // Obtener fecha de un registro
  const getDate = (obj) => {
    if (!obj) return '';
    return obj['Fecha'] || obj['fecha'] || obj['date'] || obj['Date'] || '';
  };

  // Obtener hora de un registro
  const getTime = (obj) => {
    if (!obj) return '';
    return obj['Hora'] || obj['hora'] || obj['time'] || obj['Time'] || '';
  };

  // Comparar valores para resaltar diferencias
  const isDifferent = (original, homogenized) => {
    if (!original || !homogenized) return false;
    if (original === 'ND' || homogenized === 'ND') return original !== homogenized;
    
    const origVal = parseFloat(original);
    const homogVal = parseFloat(homogenized);
    
    if (isNaN(origVal) || isNaN(homogVal)) return false;
    return Math.abs(origVal - homogVal) > 0.01;
  };

  if (mergedData.length === 0) {
    return (
      <div className="data-table-container">
        <div className="table-wrapper">
          <p style={{ padding: '20px', textAlign: 'center', color: '#999' }}>
            No hay datos disponibles. Carga un archivo JSON para visualizar los datos.
          </p>
        </div>
      </div>
    );
  }

  return (
    <div className="data-table-container">
      <div className="table-wrapper">
        <table className="data-table">
          <thead>
            <tr>
              <th colSpan="2" className="header-section">
                Fecha / Hora
              </th>
              {variables.map((variable) => (
                <th key={`${variable}-header`} colSpan="2" className="header-section">
                  {labels[variable]}
                </th>
              ))}
            </tr>
            <tr>
              <th className="sub-header">Fecha</th>
              <th className="sub-header">Hora</th>
              {variables.map((variable) => (
                <React.Fragment key={`${variable}-subheader`}>
                  <th className="sub-header original">Original</th>
                  <th className="sub-header homogenized">Homogenizado</th>
                </React.Fragment>
              ))}
            </tr>
          </thead>
          <tbody>
            {mergedData.map((row, rowIndex) => {
              const homogData = row.homogenized;
              const origData = row.original;
              const fecha = getDate(homogData);
              const hora = getTime(homogData);

              return (
                <tr key={rowIndex}>
                  <td className="date-col">{fecha}</td>
                  <td className="time-col">{hora}</td>

                  {variables.map((variable) => {
                    const origValue = getValue(origData, variable);
                    const homogValue = getValue(homogData, variable);
                    const isDiff = isDifferent(origValue, homogValue);

                    return (
                      <React.Fragment key={`${rowIndex}-${variable}`}>
                        <td
                          style={{
                            backgroundColor: isDiff ? 'rgba(255, 193, 7, 0.1)' : 'transparent',
                            fontWeight: isDiff ? '600' : 'normal'
                          }}
                        >
                          {origValue}
                        </td>
                        <td
                          style={{
                            backgroundColor: isDiff ? 'rgba(76, 175, 80, 0.1)' : 'transparent',
                            fontWeight: isDiff ? '600' : 'normal'
                          }}
                        >
                          {homogValue}
                        </td>
                      </React.Fragment>
                    );
                  })}
                </tr>
              );
            })}
          </tbody>
        </table>
      </div>
    </div>
  );
};

export default DataTable;
