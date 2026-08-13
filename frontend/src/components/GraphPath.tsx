import { Link } from 'react-router-dom'
import type { PathNode } from '../types'
import './GraphPath.css'

interface GraphPathProps {
  pathNodes: PathNode[]
  hops: number | null
}

export default function GraphPath({ pathNodes, hops }: GraphPathProps) {
  if (!pathNodes.length) {
    return null
  }

  return (
    <div>
      {hops !== null && (
        <div className="graph-path-summary">
          {hops === 0
            ? 'Same person selected.'
            : `${hops} hop${hops === 1 ? '' : 's'} of separation through the movie graph`}
        </div>
      )}
      <div className="graph-path">
        {pathNodes.map((node, index) => (
          <div key={`${node.id}-${index}`}>
            <Link to={`/people/${node.id}`} className="graph-path-node">
              <img
                className="graph-path-avatar"
                src={
                  node.photoUrl ||
                  `https://ui-avatars.com/api/?name=${encodeURIComponent(node.name)}&background=1e1e2e&color=9898b0&size=88`
                }
                alt={node.name}
              />
              <div>
                <div className="graph-path-name">{node.name}</div>
                <div className="graph-path-label">{node.label}</div>
              </div>
            </Link>
            {index < pathNodes.length - 1 && (
              <div className="graph-path-connector">
                <div className="graph-path-connector-line" />
                connected via co-starring
              </div>
            )}
          </div>
        ))}
      </div>
    </div>
  )
}
