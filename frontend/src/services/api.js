import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || '/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

/**
 * Envía datos crudos al backend para homogenización.
 * @param {Array} rawData - Array de objetos con datos de la estación.
 * @returns {Promise<Array>} - Datos homogenizados.
 */
export const homogenizeData = async (rawData) => {
  try {
    const response = await api.post('/homogenize', rawData);
    return response.data;
  } catch (error) {
    console.error('Error en homogenización:', error);
    throw error;
  }
};

/**
 * Obtiene el historial de cálculos realizados.
 * @param {number} limit - Número máximo de registros a obtener.
 * @returns {Promise<Object>} - Objeto con historial.
 */
export const getHistory = async (limit = 10) => {
  try {
    const response = await api.get('/history', { params: { limit } });
    return response.data;
  } catch (error) {
    console.error('Error obteniendo historial:', error);
    throw error;
  }
};