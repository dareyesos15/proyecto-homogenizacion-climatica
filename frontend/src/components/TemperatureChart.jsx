import React from 'react';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend,
} from 'chart.js';
import { Line } from 'react-chartjs-2';

ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend
);

const TemperatureChart = ({ originalData, homogenizedData }) => {
  // Preparar datos para la gráfica
  const prepareChartData = () => {
    // Datos originales (puntos dispersos)
    const originalPoints = originalData
      .filter(row => row.temp !== null && row.temp !== undefined)
      .map(row => ({
        x: `${row.Fecha} ${row.Hora}`,
        y: row.temp,
      }));

    // Datos homogenizados (línea continua)
    const homogenizedPoints = homogenizedData
      .filter(row => row.temp !== null && row.temp !== undefined && row.temp !== 'ND')
      .map(row => ({
        x: `${row.Fecha} ${row.Hora}`,
        y: typeof row.temp === 'string' ? parseFloat(row.temp) : row.temp,
      }));

    return {
      labels: homogenizedPoints.map(p => p.x),
      datasets: [
        {
          label: 'Temperatura Original',
          data: originalPoints,
          borderColor: 'rgb(255, 99, 132)',
          backgroundColor: 'rgba(255, 99, 132, 0.5)',
          showLine: false,
          pointRadius: 5,
          pointHoverRadius: 8,
        },
        {
          label: 'Temperatura Cincominutal',
          data: homogenizedPoints,
          borderColor: 'rgb(53, 162, 235)',
          backgroundColor: 'rgba(53, 162, 235, 0.5)',
          tension: 0.1,
        },
      ],
    };
  };

  const chartData = prepareChartData();

  const options = {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: {
        position: 'top',
      },
      title: {
        display: true,
        text: 'Comparación de Temperatura',
      },
      tooltip: {
        callbacks: {
          label: (context) => {
            let label = context.dataset.label || '';
            if (label) {
              label += ': ';
            }
            if (context.parsed.y !== null) {
              label += context.parsed.y.toFixed(2) + ' °C';
            }
            return label;
          },
        },
      },
    },
    scales: {
      x: {
        ticks: {
          maxRotation: 45,
          minRotation: 45,
        },
      },
      y: {
        title: {
          display: true,
          text: 'Temperatura (°C)',
        },
      },
    },
  };

  return (
    <div className="chart-container">
      <Line data={chartData} options={options} />
    </div>
  );
};

export default TemperatureChart;