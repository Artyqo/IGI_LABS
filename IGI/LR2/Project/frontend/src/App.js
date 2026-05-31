import React, { useState } from 'react';
import 'bootstrap/dist/css/bootstrap.min.css';

function App() {
  const [result, setResult] = useState('No request yet');
  const [loading, setLoading] = useState(false);

  const handleClick = async () => {
    setLoading(true);
    setResult('Loading...');
    try {
      const resp = await fetch('http://localhost:8000/api/ping/');
      const json = await resp.json();
      setResult(`${json.message} (${json.status})`);
    } catch (error) {
      setResult('Error contacting backend: ' + error.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="App container mt-5">
      <div className="row">
        <div className="col-md-6 offset-md-3">
          <div className="card">
            <div className="card-body">
              <h1 className="card-title text-center">Django + React + Bootstrap</h1>
              <p className="card-text">Back-end status: {result}</p>
              <button className="btn btn-primary" onClick={handleClick} disabled={loading}>
                {loading ? 'Loading...' : 'Ping Django'}
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default App;