import React, { useRef } from 'react';

const FileUpload = ({ onDataLoaded }) => {
  const fileInputRef = useRef(null);

  const handleFileChange = (event) => {
    const file = event.target.files[0];
    if (!file) return;

    const reader = new FileReader();
    reader.onload = (e) => {
      try {
        const jsonData = JSON.parse(e.target.result);
        onDataLoaded(jsonData);
      } catch (error) {
        alert('Error al parsear el archivo JSON: ' + error.message);
      }
    };
    reader.readAsText(file);
  };

  const handleButtonClick = () => {
    fileInputRef.current.click();
  };

  return (
    <div className="file-upload">
      <input
        type="file"
        ref={fileInputRef}
        onChange={handleFileChange}
        accept=".json,application/json"
        style={{ display: 'none' }}
      />
      <button onClick={handleButtonClick} className="upload-button">
        📁 Cargar archivo JSON
      </button>
    </div>
  );
};

export default FileUpload;