'use client';
import { useEffect, useState } from 'react';
import AppLayout from '@/components/AppLayout';
import { api } from '@/lib/api';

export default function LeadsPage() {
  const [leads, setLeads] = useState<any[]>([]);
  const [showModal, setShowModal] = useState(false);
  const [form, setForm] = useState({ name: '', email: '', company: '', source: 'website', notes: '' });
  const [loading, setLoading] = useState(false);

  const load = () => api.getLeads().then(setLeads).catch(() => {});

  useEffect(() => { load(); }, []);

  const handleCreate = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    try {
      await api.createLead(form);
      setShowModal(false);
      setForm({ name: '', email: '', company: '', source: 'website', notes: '' });
      load();
    } catch { }
    setLoading(false);
  };

  const handleScore = async (id: string) => {
    await api.scoreLead(id);
    load();
  };

  const handleConvert = async (id: string) => {
    if (!confirm('Convert this lead to a client?')) return;
    try {
      const result = await api.convertLead(id);
      alert(`Converted! Client ID: ${result.client_id}`);
      load();
    } catch (err: any) {
      alert(err.message);
    }
  };

  return (
    <AppLayout>
      <div className="page-header">
        <h2>Leads</h2>
        <button className="btn btn-primary" onClick={() => setShowModal(true)}>+ New Lead</button>
      </div>

      <div className="card">
        <table>
          <thead>
            <tr>
              <th>Name</th>
              <th>Company</th>
              <th>Source</th>
              <th>Status</th>
              <th>Score</th>
              <th>Actions</th>
            </tr>
          </thead>
          <tbody>
            {leads.map((lead: any) => (
              <tr key={lead.id}>
                <td>
                  <div>{lead.name}</div>
                  <div className="text-muted text-sm">{lead.email}</div>
                </td>
                <td>{lead.company || '—'}</td>
                <td>{lead.source}</td>
                <td><span className={`badge badge-${lead.status}`}>{lead.status}</span></td>
                <td>{lead.score}</td>
                <td>
                  <div className="flex gap-2">
                    <button className="btn btn-outline btn-sm" onClick={() => handleScore(lead.id)}>Score</button>
                    {lead.status !== 'converted' && (
                      <button className="btn btn-success btn-sm" onClick={() => handleConvert(lead.id)}>Convert</button>
                    )}
                  </div>
                </td>
              </tr>
            ))}
            {leads.length === 0 && (
              <tr><td colSpan={6} className="text-muted" style={{ textAlign: 'center', padding: 40 }}>No leads yet. Create one or share the intake form.</td></tr>
            )}
          </tbody>
        </table>
      </div>

      {showModal && (
        <div className="modal-overlay" onClick={() => setShowModal(false)}>
          <div className="modal" onClick={e => e.stopPropagation()}>
            <h3>New Lead</h3>
            <form onSubmit={handleCreate}>
              <div className="form-group">
                <label>Name *</label>
                <input value={form.name} onChange={e => setForm({ ...form, name: e.target.value })} required />
              </div>
              <div className="form-group">
                <label>Email *</label>
                <input type="email" value={form.email} onChange={e => setForm({ ...form, email: e.target.value })} required />
              </div>
              <div className="form-group">
                <label>Company</label>
                <input value={form.company} onChange={e => setForm({ ...form, company: e.target.value })} />
              </div>
              <div className="form-group">
                <label>Source</label>
                <select value={form.source} onChange={e => setForm({ ...form, source: e.target.value })}>
                  <option value="website">Website</option>
                  <option value="instagram">Instagram</option>
                  <option value="cold_email">Cold Email</option>
                  <option value="referral">Referral</option>
                  <option value="other">Other</option>
                </select>
              </div>
              <div className="form-group">
                <label>Notes</label>
                <textarea value={form.notes} onChange={e => setForm({ ...form, notes: e.target.value })} />
              </div>
              <div className="flex gap-2">
                <button type="submit" className="btn btn-primary" disabled={loading}>
                  {loading ? 'Creating...' : 'Create Lead'}
                </button>
                <button type="button" className="btn btn-outline" onClick={() => setShowModal(false)}>Cancel</button>
              </div>
            </form>
          </div>
        </div>
      )}
    </AppLayout>
  );
}
