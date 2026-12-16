import { NavLink } from 'react-router-dom'

import { cn } from '@/shared/lib/utils'
import styles from './header.module.scss'

interface HeaderProps {
  className?: string
}

export function Header({ className }: HeaderProps) {
  const linkClass = ({ isActive }: { isActive: boolean }) =>
    cn(styles.link, isActive && styles.active)

  return (
    <nav className={cn(styles.nav, className)}>
      <b className={styles.brand}>News Classifier</b>
      <NavLink to="/" className={linkClass} end>
        Классификатор
      </NavLink>
      <NavLink to="/stats" className={linkClass}>
        Статистика
      </NavLink>
    </nav>
  )
}
