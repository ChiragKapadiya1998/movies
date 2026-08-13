import { Route, Routes } from 'react-router-dom'
import Layout from './components/Layout'
import Home from './pages/Home'
import MovieDetail from './pages/MovieDetail'
import PersonDetail from './pages/PersonDetail'
import Explore from './pages/Explore'
import Recommendations from './pages/Recommendations'

export default function App() {
  return (
    <Routes>
      <Route element={<Layout />}>
        <Route index element={<Home />} />
        <Route path="movies/:id" element={<MovieDetail />} />
        <Route path="people/:id" element={<PersonDetail />} />
        <Route path="explore" element={<Explore />} />
        <Route path="recommendations" element={<Recommendations />} />
      </Route>
    </Routes>
  )
}
