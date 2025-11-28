import React from 'react';
import { Table, Card } from 'react-bootstrap';

const TableSection = ({ tableData }) => {
    if (!tableData || !tableData.rows || tableData.rows.length === 0) return null;

    const { columns, rows } = tableData;

    return (
        <Card className="mb-4 border-0">
            <Card.Body className="p-4">
                <h5 className="card-title mb-4 fw-bold text-primary">Detailed Data</h5>
                <div className="table-responsive">
                    <Table hover className="align-middle">
                        <thead className="bg-light">
                            <tr>
                                {columns.map((col, idx) => (
                                    <th key={idx} className="text-uppercase text-secondary small fw-bold border-0 py-3 ps-3">
                                        {col}
                                    </th>
                                ))}
                            </tr>
                        </thead>
                        <tbody>
                            {rows.map((row, rIdx) => (
                                <tr key={rIdx}>
                                    {columns.map((col, cIdx) => (
                                        <td key={cIdx} className="border-bottom py-3 ps-3 text-dark">
                                            {row[col]}
                                        </td>
                                    ))}
                                </tr>
                            ))}
                        </tbody>
                    </Table>
                </div>
            </Card.Body>
        </Card>
    );
};

export default TableSection;
