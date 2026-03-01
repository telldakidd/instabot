'use client';
import { useEffect, useState } from 'react';
import Link from 'next/link';
import AppLayout from '@/components/AppLayout';
import { api } from '@/lib/api';

export default function ClientsPage() {
  const [clients, setClients] = useState<any[]>([]);

  useEffect(() => {
    api.getClients().then(setClients).catch(() => {});
  }, []);

  return (
    <AppLayout>
      <div className="page-header">
        <h2>Clients</h2>
      </div>

      <div className="card">
        <table>
          <thead>
            <tr>
              <th>Name</th>
              <th>Company</th>
              <th>Package</th>
              <th>Retainer</th>
              <th>Status</th>
              <th>Actions</th>
            </tr>
          </thead>
          <tbody>
            {clients.map((client: any) => (
              <tr key={client.id}>
                <td>
                  <div>{client.name}</div>
                  <div className="text-muted text-sm">{client.email}</div>
                </td>
                <td>{client.company || '—'}</td>
                <td><span className={`badge badge-${client.package}`}>{client.package}</span></td>
                <td>${client.monthly_retainer.toLocaleString()}/mo</td>
                <td><span className={`badge badge-${client.status}`}>{client.status}</span></td>
                <td>
                  <Link href={`/projects?client_id=${client.id}`} className="btn btn-outline btn-sm">
                    Projects
                  </Link>
                </td>
              </tr>
            ))}
            {clients.length === 0 && (
              <tr><td colSpan={6} className="text-muted" style={{ textAlign: 'center', padding: 40 }}>No clients yet. Convert a lead to create one.</td></tr>
            )}
          </tbody>
        </table>
      </div>
    </AppLayout>
  );
}
