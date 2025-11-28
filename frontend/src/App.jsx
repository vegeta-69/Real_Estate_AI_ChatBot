import { useState } from 'react'
import axios from 'axios'
import { Container, Row, Col, Navbar } from 'react-bootstrap'
import QueryInput from './components/QueryInput'
import SummaryCard from './components/SummaryCard'
import ChartSection from './components/ChartSection'
import TableSection from './components/TableSection'
import './App.css'

function App() {
  const [loading, setLoading] = useState(false)
  const [data, setData] = useState(null)
  const [error, setError] = useState(null)

  const handleAnalyze = async (query) => {
    setLoading(true)
    setError(null)
    setData(null)

    try {
      // Use environment variable for API URL, fallback to localhost
      const apiUrl = import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000';
      const response = await axios.post(`${apiUrl}/api/analyze_query/`, {
        query: query
      })

      if (response.data.meta && response.data.meta.error) {
        setError(response.data.meta.error)
        // Still set data if available (e.g. partial data)
        setData(response.data)
      } else {
        setData(response.data)
      }

    } catch (err) {
      console.error(err)
      if (err.response) {
        // Server responded with a status other than 2xx
        setError(`Server Error: ${err.response.status} - ${err.response.statusText}`)
      } else if (err.request) {
        // Request was made but no response received
        setError("Network Error: Failed to connect to the server. Please ensure the backend is running.")
      } else {
        // Something else happened
        setError(`Error: ${err.message}`)
      }
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="min-vh-100 d-flex flex-column app-container" style={{ backgroundColor: 'var(--md-sys-color-background)' }}>
      <Navbar className="mb-5 sticky-top px-3">
        <Container fluid="xl">
          <Navbar.Brand className="d-flex align-items-center gap-2">
            <div className="d-flex align-items-center justify-content-center rounded-circle" style={{ width: 40, height: 40, backgroundColor: 'var(--md-sys-color-primary-container)', color: 'var(--md-sys-color-on-primary-container)' }}>
              <span style={{ fontSize: '1.2rem' }}>🏠</span>
            </div>
            <span style={{ letterSpacing: '0.5px' }}>Real Estate AI</span>
          </Navbar.Brand>
        </Container>
      </Navbar>

      <Container className="flex-grow-1">
        <Row className="justify-content-center">
          <Col md={10} lg={8}>
            <div className="text-center hero-section">
              <h1 className="hero-title">Real Estate Intelligence</h1>
              <p className="hero-subtitle">
                Instantly analyze market trends, compare localities, and track growth with our AI-powered assistant.
              </p>
            </div>

            <QueryInput onAnalyze={handleAnalyze} isLoading={loading} />

            <div className="results-container">
              {error && <SummaryCard error={error} />}

              {data && !error && (
                <>
                  <SummaryCard summary={data.summary} />
                  <ChartSection chartData={data.chart} />
                  <TableSection tableData={data.table} />
                </>
              )}
            </div>
          </Col>
        </Row>
      </Container>

      <footer className="text-center py-4 mt-auto">
        <p className="m-0" style={{ color: 'var(--md-sys-color-outline)', fontSize: '0.9rem' }}>
          Created by Akshay Maske ❤️
        </p>
      </footer>
    </div>
  )
}

export default App
