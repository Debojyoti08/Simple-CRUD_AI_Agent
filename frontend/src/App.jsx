import { useState, useEffect, useCallback, useRef } from 'react'
import './index.css'

const API = '/api'

// ─── helpers ────────────────────────────────────────────────────────────────
async function apiFetch(path, opts = {}) {
  const res = await fetch(`${API}${path}`, opts)
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: res.statusText }))
    throw new Error(err.detail || 'Request failed')
  }
  return res.json()
}

// ─── TableView ──────────────────────────────────────────────────────────────
function TableView({ tableName, onRefresh }) {
  const [data, setData] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)
  const [spinning, setSpinning] = useState(false)

  const load = useCallback(async () => {
    if (!tableName) return
    setLoading(true)
    setError(null)
    try {
      const d = await apiFetch(`/tables/${tableName}`)
      setData(d)
    } catch (e) {
      setError(e.message)
    } finally {
      setLoading(false)
    }
  }, [tableName])

  useEffect(() => { load() }, [load])

  // expose refresh trigger via prop
  useEffect(() => {
    if (onRefresh) onRefresh(load)
  }, [load, onRefresh])

  const handleRefresh = async () => {
    setSpinning(true)
    await load()
    setTimeout(() => setSpinning(false), 600)
  }

  if (!tableName) {
    return (
      <div className="state-box">
        <div className="state-icon">📊</div>
        <div className="state-title">No table selected</div>
        <div className="state-sub">Choose a table from the sidebar to view records</div>
      </div>
    )
  }

  if (loading) {
    return (
      <div className="state-box">
        <div className="spinner" />
        <div className="state-sub">Loading {tableName}…</div>
      </div>
    )
  }

  if (error) {
    return (
      <div className="state-box">
        <div className="state-icon">⚠️</div>
        <div className="state-title">Error</div>
        <div className="state-sub">{error}</div>
        <button className="btn btn-ghost" style={{ marginTop: 12 }} onClick={load}>Retry</button>
      </div>
    )
  }

  return (
    <div className="table-viewer">
      <div className="table-toolbar">
        <div className="table-title">
          <span>{tableName}</span>
        </div>
        {data && (
          <span className="row-count-badge">
            {data.rows.length} row{data.rows.length !== 1 ? 's' : ''}
          </span>
        )}
        <button
          id="refresh-table-btn"
          className={`refresh-btn${spinning ? ' spinning' : ''}`}
          onClick={handleRefresh}
          title="Refresh"
        >
          ↻
        </button>
      </div>

      {data && data.rows.length === 0 ? (
        <div className="state-box">
          <div className="state-icon">🗃️</div>
          <div className="state-title">Table is empty</div>
          <div className="state-sub">Use the query box to insert records</div>
        </div>
      ) : (
        <div className="table-wrapper">
          <table>
            <thead>
              <tr>
                {data?.columns.map((col) => (
                  <th key={col}>{col}</th>
                ))}
              </tr>
            </thead>
            <tbody>
              {data?.rows.map((row, i) => (
                <tr key={i}>
                  {data.columns.map((col) => (
                    <td key={col} title={row[col] ?? ''}>
                      {row[col] === null || row[col] === undefined ? (
                        <span className="null-value">NULL</span>
                      ) : (
                        String(row[col])
                      )}
                    </td>
                  ))}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  )
}

// ─── QueryPanel ─────────────────────────────────────────────────────────────
function QueryPanel({ onQueryDone }) {
  const [query, setQuery] = useState('')
  const [response, setResponse] = useState(null)
  const [status, setStatus] = useState('idle') // idle | loading | success | error
  const [history, setHistory] = useState([])
  const textareaRef = useRef(null)

  const submit = async () => {
    if (!query.trim()) return
    setStatus('loading')
    setResponse(null)
    try {
      const data = await apiFetch('/query', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ user_query: query }),
      })
      setResponse(data.response)
      setStatus('success')
      setHistory((h) => [{ q: query, r: data.response, ts: Date.now() }, ...h].slice(0, 20))
      if (onQueryDone) onQueryDone()
    } catch (e) {
      setResponse(e.message)
      setStatus('error')
    }
  }

  const handleKey = (e) => {
    if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) {
      e.preventDefault()
      submit()
    }
  }

  const reuse = (q) => {
    setQuery(q)
    textareaRef.current?.focus()
  }

  return (
    <>
      <div className="query-panel">
        <div className="query-label">Natural Language Query</div>
        <div className="query-input-row">
          <textarea
            ref={textareaRef}
            id="query-input"
            className="query-textarea"
            placeholder={'e.g. "Add a student named Alice aged 21" or "Show all teachers"'}
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            onKeyDown={handleKey}
            rows={2}
          />
          <button
            id="run-query-btn"
            className="btn btn-primary"
            onClick={submit}
            disabled={status === 'loading' || !query.trim()}
          >
            {status === 'loading' ? <span className="spinner" /> : '▶'}
            Run
          </button>
          {query && (
            <button className="btn btn-ghost" onClick={() => { setQuery(''); setResponse(null); setStatus('idle') }}>
              ✕
            </button>
          )}
        </div>
        <div style={{ fontSize: 11, color: 'var(--text-muted)', marginTop: 6 }}>
          Ctrl + Enter to run
        </div>

        {response && (
          <div className={`response-box ${status}`}>
            {response}
          </div>
        )}

        {history.length > 0 && (
          <div style={{ marginTop: 16 }}>
            <div className="query-label">Recent Queries</div>
            <div className="history-list">
              {history.slice(0, 5).map((h) => (
                <div key={h.ts} className="history-item" onClick={() => reuse(h.q)}>
                  <div className="history-q">{h.q}</div>
                  <div className="history-r">{h.r}</div>
                </div>
              ))}
            </div>
          </div>
        )}
      </div>
    </>
  )
}

// ─── App ────────────────────────────────────────────────────────────────────
export default function App() {
  const [tables, setTables] = useState([])
  const [activeTable, setActiveTable] = useState(null)
  const [loadingTables, setLoadingTables] = useState(true)
  const refreshTableRef = useRef(null)

  const loadTables = async () => {
    setLoadingTables(true)
    try {
      const data = await apiFetch('/tables')
      setTables(data.tables)
      if (!activeTable && data.tables.length > 0) {
        setActiveTable(data.tables[0])
      }
    } catch (e) {
      console.error('Failed to load tables:', e)
    } finally {
      setLoadingTables(false)
    }
  }

  useEffect(() => { loadTables() }, [])

  // After a query runs, refresh the currently viewed table
  const handleQueryDone = () => {
    if (refreshTableRef.current) refreshTableRef.current()
  }

  return (
    <div className="app-shell">
      {/* Header */}
      <header className="header">
        <div className="header-logo">
          <div className="dot">🤖</div>
          CRUD Agent
        </div>
        <span className="header-badge">FastAPI · LangChain</span>
      </header>

      {/* Sidebar */}
      <aside className="sidebar">
        <div className="sidebar-section-label">Tables</div>
        {loadingTables ? (
          <div style={{ padding: '12px 16px', color: 'var(--text-muted)', fontSize: 13 }}>
            Loading…
          </div>
        ) : tables.length === 0 ? (
          <div style={{ padding: '12px 16px', color: 'var(--text-muted)', fontSize: 12 }}>
            No tables found
          </div>
        ) : (
          tables.map((t) => (
            <div
              key={t}
              id={`sidebar-table-${t}`}
              className={`sidebar-item ${activeTable === t ? 'active' : ''}`}
              onClick={() => setActiveTable(t)}
            >
              <span className="item-icon">🗂️</span>
              {t}
            </div>
          ))
        )}

        <div className="sidebar-divider" />

        <div className="sidebar-section-label">Database</div>
        <div className="sidebar-item" style={{ cursor: 'default' }}>
          <span className="item-icon">🔌</span>
          PostgreSQL
        </div>
      </aside>

      {/* Main */}
      <main className="main-content">
        <QueryPanel onQueryDone={handleQueryDone} />
        <TableView
          tableName={activeTable}
          onRefresh={(fn) => { refreshTableRef.current = fn }}
        />
      </main>
    </div>
  )
}
