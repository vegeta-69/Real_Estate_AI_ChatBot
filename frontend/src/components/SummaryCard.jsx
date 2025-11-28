import React from 'react';
import { Card } from 'react-bootstrap';

const SummaryCard = ({ summary, error }) => {
    if (!summary && !error) return null;

    return (
        <Card className={`mb-4 border-0 ${error ? 'bg-danger-subtle' : ''}`}>
            <Card.Body className="p-4">
                <h5 className={`card-title mb-3 fw-bold ${error ? 'text-danger' : 'text-primary'}`}>
                    {error ? 'Analysis Error' : 'Market Summary'}
                </h5>
                <Card.Text className="fs-5 text-secondary" style={{ lineHeight: '1.6' }}>
                    {error || summary}
                </Card.Text>
                {error && summary && summary.startsWith("Available localities:") && (
                    <div className="mt-3">
                        <p className="text-muted small mb-2">Try one of these:</p>
                        <div className="d-flex flex-wrap gap-2">
                            {summary.replace("Available localities: ", "").split(", ").map(area => (
                                <span key={area} className="badge bg-light text-dark border">{area}</span>
                            ))}
                        </div>
                    </div>
                )}
            </Card.Body>
        </Card>
    );
};

export default SummaryCard;
