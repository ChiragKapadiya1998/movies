import { useCallback, useEffect, useState } from 'react'
import { Link, useParams } from 'react-router-dom'
import { api, ApiError } from '../api/client'
import ErrorBanner from '../components/ErrorBanner'
import EmptyState from '../components/EmptyState'
import PersonCard from '../components/PersonCard'
import { MovieCard, MovieCardSkeleton } from '../components/MovieCard'
import type { CoStar, NetworkNode, PersonDetail } from '../types'
import './PersonDetail.css'

export default function PersonDetailPage() {
  const { id } = useParams<{ id: string }>()
  const [person, setPerson] = useState<PersonDetail | null>(null)
  const [coStars, setCoStars] = useState<CoStar[]>([])
  const [network, setNetwork] = useState<NetworkNode[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)
  const [showNetwork, setShowNetwork] = useState(false)

  const load = useCallback(async () => {
    if (!id) return
    setLoading(true)
    setError(null)
    try {
      const [personData, coStarData, networkData] = await Promise.all([
        api.person(id),
        api.coStars(id),
        api.network(id),
      ])
      setPerson(personData)
      setCoStars(coStarData)
      setNetwork(networkData)
    } catch (err) {
      setPerson(null)
      setError(err instanceof ApiError ? err.message : 'Failed to load person')
    } finally {
      setLoading(false)
    }
  }, [id])

  useEffect(() => {
    load()
  }, [load])

  if (loading) {
    return (
      <div>
        <div className="skeleton" style={{ width: 200, height: 28, marginBottom: 16 }} />
        <div className="grid grid-movies">
          {Array.from({ length: 4 }).map((_, i) => (
            <MovieCardSkeleton key={i} />
          ))}
        </div>
      </div>
    )
  }

  if (error || !person) {
    return (
      <div>
        <ErrorBanner title="Could not load person" message={error ?? 'Person not found'} onRetry={load} />
        <EmptyState icon="👤" title="Person not found" />
        <Link to="/" className="btn" style={{ marginTop: '1rem', display: 'inline-flex' }}>
          Back to Home
        </Link>
      </div>
    )
  }

  return (
    <div>
      <div className="detail-hero">
        <img
          className="detail-poster"
          style={{ borderRadius: '50%', aspectRatio: '1', width: 180, height: 180 }}
          src={
            person.photoUrl ||
            `https://ui-avatars.com/api/?name=${encodeURIComponent(person.name)}&background=1e1e2e&color=9898b0&size=360`
          }
          alt={person.name}
        />
        <div className="detail-info">
          <h1>{person.name}</h1>
          {person.birthYear && (
            <div className="detail-meta">
              <span>Born {person.birthYear}</span>
            </div>
          )}
          <div style={{ display: 'flex', gap: '0.75rem', flexWrap: 'wrap', marginTop: '1rem' }}>
            <Link to={`/explore?from=${person.id}`} className="btn btn-secondary">
              Find path from here
            </Link>
            <button className="btn btn-secondary" onClick={() => setShowNetwork(!showNetwork)}>
              {showNetwork ? 'Hide' : 'Show'} co-star network
            </button>
          </div>
        </div>
      </div>

      {showNetwork && (
        <section className="detail-section">
          <h2>Co-star Network (2+ hops)</h2>
          {network.length === 0 ? (
            <EmptyState title="No network connections" />
          ) : (
            <div className="network-list">
              {network.map((node) => (
                <div key={node.id} className="network-item">
                  <Link to={`/people/${node.id}`} className="network-item-header">
                    <img
                      className="network-item-avatar"
                      src={
                        node.photoUrl ||
                        `https://ui-avatars.com/api/?name=${encodeURIComponent(node.name)}&background=1e1e2e&color=9898b0&size=80`
                      }
                      alt={node.name}
                    />
                    <div>
                      <div className="network-item-name">{node.name}</div>
                      <div className="network-item-movies">
                        Co-starred in: {node.viaMovies.map((m) => m.title).join(', ')}
                      </div>
                    </div>
                  </Link>
                  {node.secondHopConnections.length > 0 && (
                    <div className="network-second-hop">
                      <div className="network-second-hop-title">2 hops away via:</div>
                      <div className="network-second-hop-list">
                        {node.secondHopConnections.slice(0, 6).map((conn) => (
                          <Link key={conn.id} to={`/people/${conn.id}`} className="network-tag">
                            {conn.name} ({conn.viaMovie})
                          </Link>
                        ))}
                      </div>
                    </div>
                  )}
                </div>
              ))}
            </div>
          )}
        </section>
      )}

      <section className="detail-section">
        <h2>Co-stars</h2>
        {coStars.length === 0 ? (
          <EmptyState title="No co-stars found" />
        ) : (
          <div className="cast-grid">
            {coStars.map((co) => (
              <PersonCard
                key={co.id}
                id={co.id}
                name={co.name}
                photoUrl={co.photoUrl}
                meta={`${co.movieCount} shared movie${co.movieCount > 1 ? 's' : ''}`}
              />
            ))}
          </div>
        )}
      </section>

      <section className="detail-section">
        <h2>Filmography</h2>
        {person.actedIn.length === 0 && person.directed.length === 0 ? (
          <EmptyState title="No films listed" />
        ) : (
          <div className="filmography-grid">
            {[...person.actedIn, ...person.directed].map((film) => (
              <div key={film.id}>
                <MovieCard movie={film} />
                {film.role && <div className="filmography-role">as {film.role}</div>}
              </div>
            ))}
          </div>
        )}
      </section>
    </div>
  )
}
