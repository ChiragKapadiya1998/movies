import { Link } from 'react-router-dom'
import './PersonCard.css'

interface PersonCardProps {
  id: string
  name: string
  photoUrl?: string
  meta?: string
}

export default function PersonCard({ id, name, photoUrl, meta }: PersonCardProps) {
  return (
    <Link to={`/people/${id}`} className="person-card">
      <img
        className="person-card-avatar"
        src={photoUrl || `https://ui-avatars.com/api/?name=${encodeURIComponent(name)}&background=1e1e2e&color=9898b0&size=96`}
        alt={name}
      />
      <div className="person-card-info">
        <div className="person-card-name">{name}</div>
        {meta && <div className="person-card-meta">{meta}</div>}
      </div>
    </Link>
  )
}
