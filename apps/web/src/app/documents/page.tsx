'use client';
import { useEffect, useState } from 'react';
import AppLayout from '@/components/AppLayout';
import { api } from '@/lib/api';

const DOC_TYPES = [
  { value: 'proposal', label: 'Proposal' },
  { value: 'sow', label: 'Statement of Work' },
  { value: 'contract', label: 'Contract' },
  { value: 'recap', label: 'Call Recap' },
  { value: 'status_update', label: 'Status Update' },
];

export default function DocumentsPage() {
  const [documents, setDocuments] = useState<any[]>([]);
  const [leads, setLeads] = useState<any[]>([]);
  const [projects, setProjects] = useState<any[]>([]);
  const [showGenerate, setShowGenerate] = useState(false);
  const [showDoc, setShowDoc] = useState<any>(null);
  const [genForm, setGenForm] = useState({ doc_type: 'proposal', lead_id: '', project_id: '' });
  const [generating, setGenerating] = useState(false);

  const load = () => {
    api.getDocuments().then(setDocuments).catch(() => {});
  };

  useEffect(() => {
    load();
    api.getLeads().then(setLeads).catch(() => {});
    api.getProjects().then(setProjects).catch(() => {});
  }, []);

  const handleGenerate = async (e: React.FormEvent) => {
    e.preventDefault();
    setGenerating(true);
    try {
      const doc = await api.generateDocument({
        doc_type: genForm.doc_type,
        lead_id: genForm.lead_id || null,
        project_id: genForm.project_id || null,
        context: {},
      });
      setShowGenerate(false);
      setShowDoc(doc);
      load();
    } catch (err: any) {
      alert(err.message);
    }
    setGenerating(false);
  };

  return (
    <AppLayout>
      <div className="page-header">
        <h2>Documents</h2>
        <button className="btn btn-primary" onClick={() => setShowGenerate(true)}>Generate Document</button>
      </div>

      <div className="card">
        <table>
          <thead>
            <tr>
              <th>Title</th>
              <th>Type</th>
              <th>Created</th>
              <th>Action</th>
            </tr>
          </thead>
          <tbody>
            {documents.map((doc: any) => (
              <tr key={doc.id}>
                <td>{doc.title}</td>
                <td><span className="badge badge-active">{doc.doc_type}</span></td>
                <td className="text-muted text-sm">{new Date(doc.created_at).toLocaleDateString()}</td>
                <td>
                  <button className="btn btn-outline btn-sm" onClick={() => setShowDoc(doc)}>View</button>
                </td>
              </tr>
            ))}
            {documents.length === 0 && (
              <tr><td colSpan={4} className="text-muted" style={{ textAlign: 'center', padding: 40 }}>No documents yet. Generate one!</td></tr>
            )}
          </tbody>
        </table>
      </div>

      {showGenerate && (
        <div className="modal-overlay" onClick={() => setShowGenerate(false)}>
          <div className="modal" onClick={e => e.stopPropagation()}>
            <h3>Generate Document</h3>
            <form onSubmit={handleGenerate}>
              <div className="form-group">
                <label>Document Type</label>
                <select value={genForm.doc_type} onChange={e => setGenForm({ ...genForm, doc_type: e.target.value })}>
                  {DOC_TYPES.map(t => <option key={t.value} value={t.value}>{t.label}</option>)}
                </select>
              </div>
              <div className="form-group">
                <label>Lead (optional)</label>
                <select value={genForm.lead_id} onChange={e => setGenForm({ ...genForm, lead_id: e.target.value })}>
                  <option value="">— None —</option>
                  {leads.map((l: any) => <option key={l.id} value={l.id}>{l.name} ({l.company || l.email})</option>)}
                </select>
              </div>
              <div className="form-group">
                <label>Project (optional)</label>
                <select value={genForm.project_id} onChange={e => setGenForm({ ...genForm, project_id: e.target.value })}>
                  <option value="">— None —</option>
                  {projects.map((p: any) => <option key={p.id} value={p.id}>{p.name}</option>)}
                </select>
              </div>
              <div className="flex gap-2">
                <button type="submit" className="btn btn-primary" disabled={generating}>
                  {generating ? 'Generating...' : 'Generate'}
                </button>
                <button type="button" className="btn btn-outline" onClick={() => setShowGenerate(false)}>Cancel</button>
              </div>
            </form>
          </div>
        </div>
      )}

      {showDoc && (
        <div className="modal-overlay" onClick={() => setShowDoc(null)}>
          <div className="modal" onClick={e => e.stopPropagation()} style={{ maxWidth: 720 }}>
            <div className="flex justify-between items-center" style={{ marginBottom: 16 }}>
              <h3>{showDoc.title}</h3>
              <button className="btn btn-outline btn-sm" onClick={() => setShowDoc(null)}>Close</button>
            </div>
            <div className="markdown-content" style={{ whiteSpace: 'pre-wrap' }}>
              {showDoc.content}
            </div>
          </div>
        </div>
      )}
    </AppLayout>
  );
}
