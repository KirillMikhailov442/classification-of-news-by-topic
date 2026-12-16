
import { Route, Routes } from 'react-router-dom'

import { ClassifierPage } from '@/pages/classifier/ui/ClassifierPage'
import { StatsPage } from '@/pages/stats/ui/StatsPage'
import { Toaster } from '@/shared/ui/sonner'
import { Header } from '@/widgets/header/ui/Header'

export function App() {
  return (
    <>
      <Header />
      <Routes>
        <Route path="/" element={<ClassifierPage />} />
        <Route path="/stats" element={<StatsPage />} />
      </Routes>
      <Toaster position="bottom-right" />
    </>
  )
}
