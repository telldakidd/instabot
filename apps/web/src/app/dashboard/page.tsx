'use client';
import { useEffect, useState } from 'react';
import AppLayout from '@/components/AppLayout';
import { api } from '@/lib/api';

export default function DashboardPage() {
  const [stats, setStats] = useState({ leads: 0, clients: 0, projects: 0, documents: 0 });
  const [activity, setActivity] = useState<any[]>([]);

  useEffect(() => {
    Promise.all([
      api.getLeads(),
      api.getClients(),
      api.getProjects(),
      api.getDocuments(),
      api.getActivity(),
    ]).then(([leads, clients, projects, documents, activityData]) => {
      setStats({
        leads: leads.length,
        clients: clients.length,
        projects: projects.length,
        documents: documents.length,
      });
      setActivity(activityData.slice(0, 10));
    }).catch(() => {});
  }, []);

  return (
    <AppLayout>
      <div className="page-header">
        <h2>Dashboard</h2>
      </div>

      <div className="stats-grid">
        <div className="stat-card">
          <div className="label">Total Leads</div>
          <div className="value">{stats.leads}</div>
        </div>
        <div className="stat-card">
          <div className="label">Active Clients</div>
          <div className="value">{stats.clients}</div>
        </div>
        <div className="stat-card">
          <div className="label">Projects</div>
          <div className="value">{stats.projects}</div>
        </div>
        <div className="stat-card">
          <div className="label">Documents</div>
          <div className="value">{stats.documents}</div>
        </div>
      </div>

      <div className="card">
        <h3 style={{ marginBottom: 16 }}>Recent Activity</h3>
        {activity.length === 0 ? (
          <p className="text-muted text-sm">No activity yet.</p>
        ) : (
          <table>
            <thead>
              <tr>
                <th>Type</th>
                <th>Action</th>
                <th>Details</th>
                <th>When</th>
              </tr>
            </thead>
            <tbody>
              {activity.map((a: any) => (
                <tr key={a.id}>
                  <td><span className={`badge badge-${a.entity_type}`}>{a.entity_type}</span></td>
                  <td>{a.action}</td>
                  <td className="text-muted">{a.details}</td>
                  <td className="text-muted text-sm">{new Date(a.created_at).toLocaleDateString()}</td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </div>
    </AppLayout>
  );
}
