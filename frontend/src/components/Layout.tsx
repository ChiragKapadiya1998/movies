import { NavLink, Outlet } from 'react-router-dom'
import './Layout.css'

export default function Layout() {
  return (
    <div className="layout">
      <header className="header">
        <div className="container header-inner">
          <NavLink to="/" className="logo">
            <span className="logo-icon">🎬</span>
            Movie Graph Explorer
          </NavLink>
          <nav className="nav">
            <NavLink to="/" end className={({ isActive }) => `nav-link${isActive ? ' active' : ''}`}>
              Home
            </NavLink>
            <NavLink to="/explore" className={({ isActive }) => `nav-link${isActive ? ' active' : ''}`}>
              Explore
            </NavLink>
            <NavLink
              to="/recommendations"
              className={({ isActive }) => `nav-link${isActive ? ' active' : ''}`}
            >
              Recommendations
            </NavLink>
          </nav>
        </div>
      </header>
      <main className="main">
        <div className="container">
          <Outlet />
        </div>
      </main>
      <footer className="footer">
        <div className="container">Powered by CognoDB · Graph-powered movie discovery</div>
      </footer>
    </div>
  )
}
