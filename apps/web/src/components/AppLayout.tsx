'use client';
import Link from 'next/link';
import { usePathname, useRouter } from 'next/navigation';

const NAV = [
  { href: '/dashboard', label: 'Dashboard' },
  { href: '/leads', label: 'Leads' },
  { href: '/clients', label: 'Clients' },
  { href: '/projects', label: 'Projects' },
  { href: '/documents', label: 'Documents' },
];

export default function AppLayout({ children }: { children: React.ReactNode }) {
  const pathname = usePathname();
  const router = useRouter();

  const handleLogout = () => {
    localStorage.removeItem('token');
    router.push('/login');
  };

  return (
    <div className="app-layout">
      <nav className="sidebar">
        <h1>AgencyForge</h1>
        {NAV.map(({ href, label }) => (
          <Link key={href} href={href} className={pathname.startsWith(href) ? 'active' : ''}>
            {label}
          </Link>
        ))}
        <div style={{ marginTop: 'auto' }}>
          <a href="#" onClick={handleLogout} style={{ color: 'var(--danger)' }}>Logout</a>
        </div>
      </nav>
      <main className="main-content">{children}</main>
    </div>
  );
}
