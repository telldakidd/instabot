'use client';
import { useState } from 'react';
import { api } from '@/lib/api';

export default function IntakePage() {
  const [form, setForm] = useState({
    name: '', email: '', company: '', business_type: '',
    current_tools: '', pain_points: '', budget_range: '',
    timeline: '', how_found_us: '',
  });
  const [submitted, setSubmitted] = useState(false);
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    try {
      await api.submitIntake(form);
      setSubmitted(true);
    } catch { }
    setLoading(false);
  };

  const update = (field: string, value: string) => setForm({ ...form, [field]: value });

  if (submitted) {
    return (
      <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'center', minHeight: '100vh' }}>
        <div className="card" style={{ maxWidth: 500, textAlign: 'center' }}>
          <h2 style={{ marginBottom: 12 }}>Thank You!</h2>
          <p className="text-muted">We received your information and will be in touch within 2 business days.</p>
        </div>
      </div>
    );
  }

  return (
    <div style={{ maxWidth: 600, margin: '0 auto', padding: '48px 24px' }}>
      <h1 style={{ marginBottom: 8 }}>Get Started with AI Automation</h1>
      <p className="text-muted" style={{ marginBottom: 32 }}>
        Tell us about your business and we'll put together a custom plan.
      </p>

      <form onSubmit={handleSubmit} className="card">
        <div className="form-group">
          <label>Your Name *</label>
          <input value={form.name} onChange={e => update('name', e.target.value)} required />
        </div>
        <div className="form-group">
          <label>Email *</label>
          <input type="email" value={form.email} onChange={e => update('email', e.target.value)} required />
        </div>
        <div className="form-group">
          <label>Company / Business Name</label>
          <input value={form.company} onChange={e => update('company', e.target.value)} />
        </div>
        <div className="form-group">
          <label>What type of business do you run?</label>
          <input value={form.business_type} onChange={e => update('business_type', e.target.value)} placeholder="e.g., Dental practice, E-commerce, Trading firm" />
        </div>
        <div className="form-group">
          <label>What tools or software do you currently use?</label>
          <input value={form.current_tools} onChange={e => update('current_tools', e.target.value)} placeholder="e.g., Shopify, HubSpot, Google Calendar" />
        </div>
        <div className="form-group">
          <label>What are your biggest pain points?</label>
          <textarea value={form.pain_points} onChange={e => update('pain_points', e.target.value)} placeholder="What process takes too long or causes the most frustration?" />
        </div>
        <div className="form-group">
          <label>Budget Range</label>
          <select value={form.budget_range} onChange={e => update('budget_range', e.target.value)}>
            <option value="">Select...</option>
            <option value="$1K-$3K">$1K - $3K</option>
            <option value="$3K-$7K">$3K - $7K</option>
            <option value="$7K-$15K">$7K - $15K</option>
            <option value="$15K+">$15K+</option>
            <option value="Not sure">Not sure yet</option>
          </select>
        </div>
        <div className="form-group">
          <label>Timeline</label>
          <select value={form.timeline} onChange={e => update('timeline', e.target.value)}>
            <option value="">Select...</option>
            <option value="ASAP">ASAP</option>
            <option value="This month">This month</option>
            <option value="This quarter">This quarter</option>
            <option value="Just exploring">Just exploring</option>
          </select>
        </div>
        <div className="form-group">
          <label>How did you find us?</label>
          <select value={form.how_found_us} onChange={e => update('how_found_us', e.target.value)}>
            <option value="">Select...</option>
            <option value="Instagram">Instagram</option>
            <option value="Referral">Referral</option>
            <option value="Google">Google</option>
            <option value="Other">Other</option>
          </select>
        </div>

        <button type="submit" className="btn btn-primary" style={{ width: '100%', marginTop: 8 }} disabled={loading}>
          {loading ? 'Submitting...' : 'Submit'}
        </button>
      </form>
    </div>
  );
}
