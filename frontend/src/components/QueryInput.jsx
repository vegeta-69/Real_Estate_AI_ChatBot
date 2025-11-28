import React, { useState } from 'react';
import { Form, Button, InputGroup } from 'react-bootstrap';

const QueryInput = ({ onAnalyze, isLoading }) => {
  const [query, setQuery] = useState('');

  const handleSubmit = (e) => {
    e.preventDefault();
    if (query.trim()) {
      onAnalyze(query);
    }
  };

  return (
    <Form onSubmit={handleSubmit} className="mb-5 position-relative">
      <div className="input-wrapper shadow-lg rounded-pill bg-white p-1 p-md-2 d-flex align-items-center">
        <Form.Control
          className="border-0 shadow-none bg-transparent ps-3 ps-md-4"
          placeholder="Ask about real estate..."
          aria-label="Real Estate Query"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          disabled={isLoading}
          style={{ fontSize: '1rem', height: '45px' }}
        />
        <Button
          variant="primary"
          type="submit"
          disabled={isLoading}
          className="rounded-pill px-3 px-md-4 py-2 ms-1 ms-md-2"
          style={{ minWidth: '100px' }}
        >
          {isLoading ? (
            <>
              <span className="spinner-border spinner-border-sm me-2" role="status" aria-hidden="true"></span>
              Analyzing
            </>
          ) : 'Analyze'}
        </Button>
      </div>
    </Form>
  );
};

export default QueryInput;
