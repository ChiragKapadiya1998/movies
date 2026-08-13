import { useCallback, useEffect, useState } from 'react'
import { useSearchParams } from 'react-router-dom'
import { api, ApiError } from '../api/client'
import ErrorBanner from '../components/ErrorBanner'
import EmptyState from '../components/EmptyState'
import GraphPath from '../components/GraphPath'
import PersonCard from '../components/PersonCard'
import type { CastMember, PersonDetail, ShortestPathResult } from '../types'
import './Explore.css'

function mergePeople(existing: PersonDetail[], extra: PersonDetail[]): PersonDetail[] {
  const byId = new Map(existing.map((p) => [p.id, p]))
  for (const person of extra) {
    byId.set(person.id, person)
  }
  return Array.from(byId.values()).sort((a, b) => a.name.localeCompare(b.name))
}

export default function ExplorePage() {
  const [searchParams] = useSearchParams()
  const fromParam = searchParams.get('from') ?? ''
  const [people, setPeople] = useState<PersonDetail[]>([])
  const [fromId, setFromId] = useState(fromParam)
  const [toId, setToId] = useState('')
  const [path, setPath] = useState<ShortestPathResult | null>(null)
  const [collaborators, setCollaborators] = useState<{ id: string; name: string; photoUrl?: string }[]>([])
  const [loading, setLoading] = useState(false)
  const [initialLoading, setInitialLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)
  const [searched, setSearched] = useState(false)

  useEffect(() => {
    setFromId(fromParam)
  }, [fromParam])

  useEffect(() => {
    setPath(null)
    setCollaborators([])
    setSearched(false)
  }, [fromId, toId])

  useEffect(() => {
    async function loadPeople() {
      try {
        const featured = await api.featuredMovies()
        const personIds = new Set<string>()
        for (const movie of featured.slice(0, 8)) {
          const detail = await api.movie(movie.id)
          detail.cast.slice(0, 3).forEach((c: CastMember) => personIds.add(c.id))
        }
        let personDetails = await Promise.all(
          Array.from(personIds)
            .slice(0, 20)
            .map((id) => api.person(id)),
        )

        if (fromParam && !personIds.has(fromParam)) {
          try {
            const fromPerson = await api.person(fromParam)
            personDetails = mergePeople(personDetails, [fromPerson])
          } catch {
            // Keep dropdown usable even if deep-linked person is missing
          }
        }

        setPeople(mergePeople([], personDetails))
      } catch {
        if (fromParam) {
          try {
            const fromPerson = await api.person(fromParam)
            setPeople([fromPerson])
          } catch {
            setPeople([])
          }
        } else {
          setPeople([])
        }
      } finally {
        setInitialLoading(false)
      }
    }
    loadPeople()
  }, [fromParam])

  const findPath = useCallback(async () => {
    if (!fromId || !toId) return
    setLoading(true)
    setError(null)
    setSearched(true)
    try {
      const [pathResult, sharedResult] = await Promise.all([
        api.shortestPath(fromId, toId),
        api.sharedCollaborators(fromId, toId),
      ])
      setPath(pathResult)
      setCollaborators(sharedResult)
    } catch (err) {
      setPath(null)
      setCollaborators([])
      setError(err instanceof ApiError ? err.message : 'Failed to find path')
    } finally {
      setLoading(false)
    }
  }, [fromId, toId])

  const fromName = people.find((p) => p.id === fromId)?.name ?? 'Selected actor'
  const toName = people.find((p) => p.id === toId)?.name ?? 'Selected actor'

  return (
    <div>
      <h1 className="page-title">Explore Connections</h1>
      <p className="page-subtitle">
        Find the shortest path between two actors through shared movies — a query that is natural in a
        graph database but awkward in SQL.
      </p>

      {error && <ErrorBanner message={error} onRetry={findPath} />}

      <div className="explore-form">
        <div className="explore-field">
          <label htmlFor="from-actor">From actor</label>
          <select
            id="from-actor"
            value={fromId}
            onChange={(e) => setFromId(e.target.value)}
            disabled={initialLoading}
          >
            <option value="">Select actor…</option>
            {people.map((p) => (
              <option key={p.id} value={p.id}>
                {p.name}
              </option>
            ))}
          </select>
        </div>
        <div className="explore-arrow">→</div>
        <div className="explore-field">
          <label htmlFor="to-actor">To actor</label>
          <select
            id="to-actor"
            value={toId}
            onChange={(e) => setToId(e.target.value)}
            disabled={initialLoading}
          >
            <option value="">Select actor…</option>
            {people.map((p) => (
              <option key={p.id} value={p.id}>
                {p.name}
              </option>
            ))}
          </select>
        </div>
      </div>

      <button className="btn" onClick={findPath} disabled={!fromId || !toId || loading}>
        {loading ? 'Searching graph…' : 'Find shortest path'}
      </button>

      <div className="explore-results" style={{ marginTop: '2rem' }}>
        {!searched && (
          <EmptyState
            icon="🔗"
            title="Pick two actors to compare"
            description="We'll traverse the movie graph to find how they're connected through co-starring roles."
          />
        )}

        {searched && !loading && path && path.pathNodes.length === 0 && (
          <EmptyState
            icon="🚫"
            title="No path found"
            description={`Could not find a connection between ${fromName} and ${toName} within 6 hops.`}
          />
        )}

        {searched && !loading && path && path.pathNodes.length > 0 && (
          <section>
            <h2 className="section-title">
              Path: {fromName} → {toName}
            </h2>
            <GraphPath pathNodes={path.pathNodes} hops={path.hops} />
          </section>
        )}

        {searched && !loading && collaborators.length > 0 && (
          <section>
            <h2 className="section-title">Shared Collaborators</h2>
            <p style={{ color: 'var(--text-muted)', marginBottom: '1rem', fontSize: '0.9rem' }}>
              Actors who co-starred with both {fromName} and {toName}
            </p>
            <div className="cast-grid">
              {collaborators.map((c) => (
                <PersonCard key={c.id} id={c.id} name={c.name} photoUrl={c.photoUrl} />
              ))}
            </div>
          </section>
        )}
      </div>
    </div>
  )
}
