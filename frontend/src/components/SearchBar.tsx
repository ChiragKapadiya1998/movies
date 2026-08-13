import { useEffect, useRef, useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { api } from '../api/client'
import type { SearchResult } from '../types'
import './SearchBar.css'

interface SearchBarProps {
  placeholder?: string
  autoFocus?: boolean
}

export default function SearchBar({
  placeholder = 'Search movies and actors…',
  autoFocus = false,
}: SearchBarProps) {
  const [query, setQuery] = useState('')
  const [results, setResults] = useState<SearchResult[]>([])
  const [loading, setLoading] = useState(false)
  const [open, setOpen] = useState(false)
  const wrapperRef = useRef<HTMLDivElement>(null)
  const navigate = useNavigate()

  useEffect(() => {
    if (query.trim().length < 2) {
      setResults([])
      setOpen(false)
      return
    }

    const timer = setTimeout(async () => {
      setLoading(true)
      try {
        const data = await api.search(query.trim())
        setResults(data)
        setOpen(true)
      } catch {
        setResults([])
      } finally {
        setLoading(false)
      }
    }, 300)

    return () => clearTimeout(timer)
  }, [query])

  useEffect(() => {
    function handleClickOutside(event: MouseEvent) {
      if (wrapperRef.current && !wrapperRef.current.contains(event.target as Node)) {
        setOpen(false)
      }
    }
    document.addEventListener('mousedown', handleClickOutside)
    return () => document.removeEventListener('mousedown', handleClickOutside)
  }, [])

  function navigateToResult(result: SearchResult) {
    setOpen(false)
    setQuery('')
    navigate(result.type === 'movie' ? `/movies/${result.id}` : `/people/${result.id}`)
  }

  return (
    <div className="search-wrapper" ref={wrapperRef}>
      <span className="search-icon">🔍</span>
      <input
        className="search-input"
        type="search"
        value={query}
        onChange={(e) => setQuery(e.target.value)}
        onFocus={() => results.length > 0 && setOpen(true)}
        placeholder={placeholder}
        autoFocus={autoFocus}
        aria-label="Search movies and actors"
      />
      {open && (
        <div className="search-results">
          {loading && <div className="search-empty">Searching…</div>}
          {!loading && results.length === 0 && (
            <div className="search-empty">No results for &ldquo;{query}&rdquo;</div>
          )}
          {!loading &&
            results.map((result) => (
              <div
                key={`${result.type}-${result.id}`}
                className="search-result-item"
                onClick={() => navigateToResult(result)}
                role="button"
                tabIndex={0}
                onKeyDown={(e) => e.key === 'Enter' && navigateToResult(result)}
              >
                <img
                  className="search-result-avatar"
                  src={result.imageUrl || `https://ui-avatars.com/api/?name=${encodeURIComponent(result.name)}&background=1e1e2e&color=9898b0&size=72`}
                  alt=""
                />
                <div className="search-result-meta">
                  <div className="search-result-name">{result.name}</div>
                  <div className="search-result-type">
                    {result.type === 'movie' ? `Movie · ${result.year}` : 'Actor / Director'}
                  </div>
                </div>
              </div>
            ))}
        </div>
      )}
    </div>
  )
}
