'use client';
import { useEffect, useState } from 'react';
import { useSearchParams } from 'next/navigation';
import AppLayout from '@/components/AppLayout';
import { api } from '@/lib/api';

export default function ProjectsPage() {
  const searchParams = useSearchParams();
  const clientId = searchParams.get('client_id');
  const [projects, setProjects] = useState<any[]>([]);
  const [selectedProject, setSelectedProject] = useState<any>(null);
  const [tasks, setTasks] = useState<any[]>([]);
  const [newTask, setNewTask] = useState('');

  useEffect(() => {
    const params = clientId ? `client_id=${clientId}` : '';
    api.getProjects(params).then(setProjects).catch(() => {});
  }, [clientId]);

  const selectProject = async (project: any) => {
    setSelectedProject(project);
    const t = await api.getTasks(project.id);
    setTasks(t);
  };

  const addTask = async () => {
    if (!newTask.trim() || !selectedProject) return;
    await api.createTask(selectedProject.id, { title: newTask });
    setNewTask('');
    const t = await api.getTasks(selectedProject.id);
    setTasks(t);
  };

  const moveTask = async (taskId: string, status: string) => {
    await api.updateTask(taskId, { status });
    if (selectedProject) {
      const t = await api.getTasks(selectedProject.id);
      setTasks(t);
    }
  };

  const columns = ['backlog', 'in_progress', 'done'];

  return (
    <AppLayout>
      <div className="page-header">
        <h2>Projects</h2>
      </div>

      {!selectedProject ? (
        <div className="card">
          <table>
            <thead>
              <tr>
                <th>Project</th>
                <th>Status</th>
                <th>Package</th>
                <th>Created</th>
              </tr>
            </thead>
            <tbody>
              {projects.map((p: any) => (
                <tr key={p.id} onClick={() => selectProject(p)} style={{ cursor: 'pointer' }}>
                  <td>
                    <div>{p.name}</div>
                    <div className="text-muted text-sm">{p.description}</div>
                  </td>
                  <td><span className={`badge badge-${p.status}`}>{p.status}</span></td>
                  <td>{p.package || '—'}</td>
                  <td className="text-muted text-sm">{new Date(p.created_at).toLocaleDateString()}</td>
                </tr>
              ))}
              {projects.length === 0 && (
                <tr><td colSpan={4} className="text-muted" style={{ textAlign: 'center', padding: 40 }}>No projects yet.</td></tr>
              )}
            </tbody>
          </table>
        </div>
      ) : (
        <>
          <div className="flex items-center gap-4 mb-4">
            <button className="btn btn-outline btn-sm" onClick={() => setSelectedProject(null)}>Back</button>
            <h3>{selectedProject.name}</h3>
            <span className={`badge badge-${selectedProject.status}`}>{selectedProject.status}</span>
          </div>

          <div className="flex gap-2 mb-4">
            <input
              placeholder="New task..."
              value={newTask}
              onChange={e => setNewTask(e.target.value)}
              onKeyDown={e => e.key === 'Enter' && addTask()}
              style={{ maxWidth: 400 }}
            />
            <button className="btn btn-primary btn-sm" onClick={addTask}>Add</button>
          </div>

          <div className="kanban">
            {columns.map(col => (
              <div key={col} className="kanban-column">
                <h3>{col.replace('_', ' ')} ({tasks.filter(t => t.status === col).length})</h3>
                {tasks.filter(t => t.status === col).map(task => (
                  <div key={task.id} className="kanban-card">
                    <div style={{ fontSize: 14, marginBottom: 8 }}>{task.title}</div>
                    <div className="flex gap-2">
                      {col !== 'backlog' && (
                        <button className="btn btn-outline btn-sm" onClick={() => moveTask(task.id, columns[columns.indexOf(col) - 1])}>
                          ←
                        </button>
                      )}
                      {col !== 'done' && (
                        <button className="btn btn-outline btn-sm" onClick={() => moveTask(task.id, columns[columns.indexOf(col) + 1])}>
                          →
                        </button>
                      )}
                    </div>
                  </div>
                ))}
              </div>
            ))}
          </div>
        </>
      )}
    </AppLayout>
  );
}
