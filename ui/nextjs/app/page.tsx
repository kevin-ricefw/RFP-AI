'use client';

import { FormEvent, useEffect, useRef, useState } from 'react';

// ── Types ─────────────────────────────────────────────────────────────────────
type Mode = 'rfp' | 'project';

type Rfe = {
  id: number; rfe_id: string; client_name: string;
  rfe_name: string; rfe_date: string; created_at: string;
};
type RfeDocument = {
  id: number; rfe_id: string; filename: string;
  s3_address: string; uploaded_at: string;
};
type CommunicationItem = {
  id: number; rfe_id: string; question: string;
  answer: string; created_at: string; project_id?: string;
};
type Project = {
  id: number; project_id: string; project_name: string; created_at: string;
};
type ProjectDocument = {
  id: number; project_id: string; filename: string;
  category: string; file_path: string; uploaded_at: string;
};
type Modal = { url: string; filename: string } | null;

const DOC_CATEGORIES = ['docs', 'compliance', 'certifications', 'glossary', 'other'];

async function proxyFetch(path: string, init?: RequestInit) {
  const res = await fetch(`/api/proxy/${path}`, init);
  if (!res.ok) throw new Error((await res.text()) || `Request failed: ${res.status}`);
  return res;
}

function rfeFileUrl(doc: RfeDocument): string {
  return '/api/proxy' + doc.s3_address;
}
function projectFileUrl(doc: ProjectDocument): string {
  const rel = doc.file_path.replace(/\\/g, '/').replace(/^data\/projects\//, '');
  return '/api/proxy/files/projects/' + rel;
}

// ── Component ─────────────────────────────────────────────────────────────────
export default function HomePage() {
  const [mode, setMode] = useState<Mode>('rfp');

  // RFP state
  const [rfes, setRfes] = useState<Rfe[]>([]);
  const [selectedRfe, setSelectedRfe] = useState('');
  const [showCreateRfe, setShowCreateRfe] = useState(false);
  const [newClientName, setNewClientName] = useState('');
  const [newRfeName, setNewRfeName] = useState('');
  const [newRfeDate, setNewRfeDate] = useState('');
  const [rfeDocuments, setRfeDocuments] = useState<RfeDocument[]>([]);
  const rfpFileRef = useRef<HTMLInputElement>(null);
  const [rfpUploadFile, setRfpUploadFile] = useState<File | null>(null);

  // Project state
  const [projects, setProjects] = useState<Project[]>([]);
  const [selectedProject, setSelectedProject] = useState('');
  const [showCreateProject, setShowCreateProject] = useState(false);
  const [newProjectName, setNewProjectName] = useState('');
  const [projectDocuments, setProjectDocuments] = useState<ProjectDocument[]>([]);
  const [projUploadFile, setProjUploadFile] = useState<File | null>(null);
  const [uploadCategory, setUploadCategory] = useState('docs');
  const projFileRef = useRef<HTMLInputElement>(null);

  // Document viewer modal
  const [modal, setModal] = useState<Modal>(null);

  // Chat state
  const [chatHistory, setChatHistory] = useState<CommunicationItem[]>([]);
  const [question, setQuestion] = useState('');
  const [chatProject, setChatProject] = useState('');
  const [isAsking, setIsAsking] = useState(false);
  const chatEndRef = useRef<HTMLDivElement>(null);

  // UI
  const [statusMessage, setStatusMessage] = useState('');
  const [errorMessage, setErrorMessage] = useState('');
  const [loading, setLoading] = useState(false);

  // ── Effects ────────────────────────────────────────────────────────────────
  useEffect(() => { loadRfes(); loadProjects(); }, []);

  useEffect(() => {
    if (selectedRfe) { loadRfeDocuments(selectedRfe); loadChatHistory(selectedRfe); }
    else { setRfeDocuments([]); setChatHistory([]); }
  }, [selectedRfe]);

  useEffect(() => {
    if (selectedProject) loadProjectDocuments(selectedProject);
    else setProjectDocuments([]);
  }, [selectedProject]);

  useEffect(() => {
    chatEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [chatHistory, isAsking]);

  useEffect(() => {
    const onKey = (e: KeyboardEvent) => { if (e.key === 'Escape') setModal(null); };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, []);

  // ── Helpers ────────────────────────────────────────────────────────────────
  function showSuccess(msg: string) {
    setStatusMessage(msg); setErrorMessage('');
    setTimeout(() => setStatusMessage(''), 4000);
  }
  function showError(msg: string) {
    setErrorMessage(msg); setStatusMessage('');
    setTimeout(() => setErrorMessage(''), 5000);
  }

  // ── Data loaders ───────────────────────────────────────────────────────────
  async function loadRfes() {
    try {
      const data = (await (await proxyFetch('api/rfes')).json()) as Rfe[];
      setRfes(data);
      if (data.length > 0) setSelectedRfe(prev => prev || data[0].rfe_id);
    } catch { /* backend offline */ }
  }
  async function loadRfeDocuments(rfeId: string) {
    try { setRfeDocuments((await (await proxyFetch(`api/rfes/${rfeId}/documents`)).json()) as RfeDocument[]); }
    catch { setRfeDocuments([]); }
  }
  async function loadChatHistory(rfeId: string) {
    try { setChatHistory((await (await proxyFetch(`api/rfes/${rfeId}/communication`)).json()) as CommunicationItem[]); }
    catch { setChatHistory([]); }
  }
  async function loadProjects() {
    try {
      const data = (await (await proxyFetch('api/projects')).json()) as Project[];
      setProjects(data);
      if (data.length > 0) setSelectedProject(prev => prev || data[0].project_id);
    } catch { /* backend offline */ }
  }
  async function loadProjectDocuments(projectId: string) {
    try { setProjectDocuments((await (await proxyFetch(`api/projects/${projectId}/documents`)).json()) as ProjectDocument[]); }
    catch { setProjectDocuments([]); }
  }

  // ── RFP actions ────────────────────────────────────────────────────────────
  async function handleCreateRfe(e: FormEvent) {
    e.preventDefault();
    if (!newClientName.trim() || !newRfeName.trim()) { showError('Client name and RFP name are required.'); return; }
    setLoading(true);
    try {
      const rfe = (await (await proxyFetch('api/rfes/create', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ client_name: newClientName.trim(), rfe_name: newRfeName.trim(), rfe_date: newRfeDate || new Date().toISOString().split('T')[0] }),
      })).json()) as Rfe;
      setRfes(prev => [...prev, rfe]);
      setSelectedRfe(rfe.rfe_id);
      setNewClientName(''); setNewRfeName(''); setNewRfeDate('');
      setShowCreateRfe(false);
      showSuccess(`RFP "${rfe.rfe_name}" created.`);
    } catch (err) { showError(`Create failed: ${(err as Error).message}`); }
    setLoading(false);
  }

  async function handleDeleteRfe() {
    if (!selectedRfe) return;
    const rfe = rfes.find(r => r.rfe_id === selectedRfe);
    if (!confirm(`Delete "${rfe?.rfe_name}" and all its data?`)) return;
    setLoading(true);
    try {
      await proxyFetch(`api/rfes/${selectedRfe}`, { method: 'DELETE' });
      const remaining = rfes.filter(r => r.rfe_id !== selectedRfe);
      setRfes(remaining);
      setSelectedRfe(remaining[0]?.rfe_id ?? '');
      showSuccess('RFP deleted.');
    } catch (err) { showError(`Delete failed: ${(err as Error).message}`); }
    setLoading(false);
  }

  async function handleUploadAndParse(e: FormEvent) {
    e.preventDefault();
    if (!rfpUploadFile || !selectedRfe) { showError(!rfpUploadFile ? 'Choose a file.' : 'Select an RFP.'); return; }
    setLoading(true);
    try {
      const f1 = new FormData(); f1.append('file', rfpUploadFile);
      await proxyFetch('api/upload-rfp', { method: 'POST', body: f1 });
      const f2 = new FormData(); f2.append('file', rfpUploadFile);
      await proxyFetch(`api/rfes/${selectedRfe}/upload-document`, { method: 'POST', body: f2 });
      await loadRfeDocuments(selectedRfe);
      setRfpUploadFile(null);
      if (rfpFileRef.current) rfpFileRef.current.value = '';
      showSuccess(`"${rfpUploadFile.name}" uploaded and parsed.`);
    } catch (err) { showError(`Upload failed: ${(err as Error).message}`); }
    setLoading(false);
  }

  async function handleUploadRfeDoc(e: FormEvent) {
    e.preventDefault();
    if (!rfpUploadFile || !selectedRfe) { showError(!rfpUploadFile ? 'Choose a file.' : 'Select an RFP.'); return; }
    setLoading(true);
    try {
      const f = new FormData(); f.append('file', rfpUploadFile);
      await proxyFetch(`api/rfes/${selectedRfe}/upload-document`, { method: 'POST', body: f });
      await loadRfeDocuments(selectedRfe);
      setRfpUploadFile(null);
      if (rfpFileRef.current) rfpFileRef.current.value = '';
      showSuccess(`"${rfpUploadFile.name}" uploaded.`);
    } catch (err) { showError(`Upload failed: ${(err as Error).message}`); }
    setLoading(false);
  }

  async function handleDeleteRfeDoc(docId: number) {
    setLoading(true);
    try {
      await proxyFetch(`api/rfes/documents/${docId}`, { method: 'DELETE' });
      setRfeDocuments(prev => prev.filter(d => d.id !== docId));
    } catch (err) { showError(`Delete failed: ${(err as Error).message}`); }
    setLoading(false);
  }

  // ── Project actions ────────────────────────────────────────────────────────
  async function handleCreateProject(e: FormEvent) {
    e.preventDefault();
    if (!newProjectName.trim()) { showError('Project name is required.'); return; }
    setLoading(true);
    try {
      const project = (await (await proxyFetch('api/projects/create', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ project_name: newProjectName.trim() }),
      })).json()) as Project;
      setProjects(prev => [...prev, project]);
      setSelectedProject(project.project_id);
      setNewProjectName(''); setShowCreateProject(false);
      showSuccess(`Project "${project.project_name}" created.`);
    } catch (err) { showError(`Create failed: ${(err as Error).message}`); }
    setLoading(false);
  }

  async function handleDeleteProject() {
    if (!selectedProject) return;
    const proj = projects.find(p => p.project_id === selectedProject);
    if (!confirm(`Delete project "${proj?.project_name}" and all its documents?`)) return;
    setLoading(true);
    try {
      await proxyFetch(`api/projects/${selectedProject}`, { method: 'DELETE' });
      const remaining = projects.filter(p => p.project_id !== selectedProject);
      setProjects(remaining);
      setSelectedProject(remaining[0]?.project_id ?? '');
      showSuccess('Project deleted.');
    } catch (err) { showError(`Delete failed: ${(err as Error).message}`); }
    setLoading(false);
  }

  async function handleUploadProjectDoc(e: FormEvent) {
    e.preventDefault();
    if (!projUploadFile || !selectedProject) { showError(!projUploadFile ? 'Choose a file.' : 'Select a project.'); return; }
    setLoading(true);
    try {
      const f = new FormData();
      f.append('file', projUploadFile); f.append('project_id', selectedProject); f.append('category', uploadCategory);
      await proxyFetch('api/projects/upload-document', { method: 'POST', body: f });
      await loadProjectDocuments(selectedProject);
      setProjUploadFile(null);
      if (projFileRef.current) projFileRef.current.value = '';
      showSuccess(`"${projUploadFile.name}" uploaded to ${uploadCategory}.`);
    } catch (err) { showError(`Upload failed: ${(err as Error).message}`); }
    setLoading(false);
  }

  async function handleDeleteProjectDoc(docId: number) {
    setLoading(true);
    try {
      await proxyFetch(`api/projects/documents/${docId}`, { method: 'DELETE' });
      setProjectDocuments(prev => prev.filter(d => d.id !== docId));
    } catch (err) { showError(`Delete failed: ${(err as Error).message}`); }
    setLoading(false);
  }

  // ── Chat ───────────────────────────────────────────────────────────────────
  async function handleAskQuestion(e?: FormEvent) {
    e?.preventDefault();
    if (!question.trim()) return;
    if (!selectedRfe) { showError('Select an RFP first.'); return; }
    const q = question.trim();
    setQuestion('');
    setIsAsking(true);
    try {
      await proxyFetch('api/ask', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ question: q, rfe_id: selectedRfe, project_id: chatProject || undefined }),
      });
      await loadChatHistory(selectedRfe);
    } catch (err) {
      showError(`Question failed: ${(err as Error).message}`);
      setQuestion(q);
    }
    setIsAsking(false);
  }

  // ── Derived ────────────────────────────────────────────────────────────────
  const selectedRfeData = rfes.find(r => r.rfe_id === selectedRfe);
  const selectedProjectData = projects.find(p => p.project_id === selectedProject);
  const docsByCategory = DOC_CATEGORIES.reduce<Record<string, ProjectDocument[]>>((acc, cat) => {
    acc[cat] = projectDocuments.filter(d => d.category === cat);
    return acc;
  }, {});
  const isPdf = (f: string) => f.toLowerCase().endsWith('.pdf');

  // ── Render ─────────────────────────────────────────────────────────────────
  return (
    <div className="app">

      {/* ── Header: brand + mode toggle only ── */}
      <header className="app-header">
        <div className="header-brand">
          <span className="brand-icon">📋</span>
          <h1>RFP Response Copilot</h1>
        </div>
        <nav className="mode-toggle">
          <button type="button" className={`mode-btn ${mode === 'rfp' ? 'active' : ''}`} onClick={() => setMode('rfp')}>
            RFPs
          </button>
          <button type="button" className={`mode-btn ${mode === 'project' ? 'active' : ''}`} onClick={() => setMode('project')}>
            Projects
          </button>
        </nav>
      </header>

      {/* ── Status bar ── */}
      {(statusMessage || errorMessage) && (
        <div className={`status-bar ${statusMessage ? 'status-success' : 'status-error'}`}>
          {statusMessage || errorMessage}
        </div>
      )}

      {/* ── Workspaces ── */}
      {mode === 'rfp' ? (

        /* ══ RFP WORKSPACE ══ */
        <div className="workspace">

          {/* Left — RFP selector + docs */}
          <aside className="panel docs-panel">

            {/* RFP selector section */}
            <div className="panel-selector">
              <div className="selector-row">
                <select
                  className="selector-select"
                  value={selectedRfe}
                  onChange={e => { setSelectedRfe(e.target.value); setShowCreateRfe(false); }}
                >
                  <option value="">Select RFP…</option>
                  {rfes.map(r => (
                    <option key={r.rfe_id} value={r.rfe_id}>{r.client_name} — {r.rfe_name}</option>
                  ))}
                </select>
                <button
                  type="button"
                  className={`btn btn-sm ${showCreateRfe ? 'btn-muted' : 'btn-primary'}`}
                  onClick={() => setShowCreateRfe(v => !v)}
                >
                  {showCreateRfe ? '✕' : '+ New'}
                </button>
                {selectedRfe && (
                  <button type="button" className="btn btn-sm btn-danger" onClick={handleDeleteRfe} disabled={loading}>
                    Delete
                  </button>
                )}
              </div>

              {/* Inline RFP create form */}
              {showCreateRfe && (
                <form className="inline-create" onSubmit={handleCreateRfe}>
                  <div className="inline-field">
                    <label>Client Name</label>
                    <input value={newClientName} onChange={e => setNewClientName(e.target.value)} placeholder="e.g. Acme Corp" />
                  </div>
                  <div className="inline-field">
                    <label>RFP Name</label>
                    <input value={newRfeName} onChange={e => setNewRfeName(e.target.value)} placeholder="e.g. Q4 Infrastructure RFP" />
                  </div>
                  <div className="inline-field">
                    <label>Date</label>
                    <input type="date" value={newRfeDate} onChange={e => setNewRfeDate(e.target.value)} />
                  </div>
                  <div className="inline-actions">
                    <button type="submit" className="btn btn-primary btn-sm" disabled={loading}>Create RFP</button>
                    <button type="button" className="btn btn-muted btn-sm" onClick={() => setShowCreateRfe(false)}>Cancel</button>
                  </div>
                </form>
              )}

              {/* Selected RFP info */}
              {selectedRfeData && !showCreateRfe && (
                <div className="selector-info">
                  <span className="selector-info-name">{selectedRfeData.rfe_name}</span>
                  <span className="selector-info-meta">{selectedRfeData.client_name} · {selectedRfeData.rfe_date}</span>
                </div>
              )}
            </div>

            {/* Docs area */}
            {!selectedRfe ? (
              <div className="panel-empty">
                <p>Select an RFP above or create a new one to manage its documents.</p>
              </div>
            ) : (
              <>
                <div className="upload-box">
                  <input ref={rfpFileRef} type="file" accept=".pdf,.docx" className="file-input"
                    onChange={e => setRfpUploadFile(e.target.files?.[0] ?? null)} />
                  <div className="upload-btns">
                    <button type="button" className="btn btn-primary btn-sm" onClick={handleUploadAndParse} disabled={loading || !rfpUploadFile}>
                      Upload &amp; Parse
                    </button>
                    <button type="button" className="btn btn-muted btn-sm" onClick={handleUploadRfeDoc} disabled={loading || !rfpUploadFile}>
                      Upload Only
                    </button>
                  </div>
                </div>

                <div className="doc-list">
                  {rfeDocuments.length === 0 ? (
                    <p className="hint">No documents uploaded yet.</p>
                  ) : rfeDocuments.map(doc => (
                    <div key={doc.id} className="doc-item">
                      <span className="doc-type-badge">{isPdf(doc.filename) ? 'PDF' : 'DOC'}</span>
                      <span className="doc-name" title={doc.filename}>{doc.filename}</span>
                      <button type="button" className="btn-view"
                        onClick={() => setModal({ url: rfeFileUrl(doc), filename: doc.filename })}>
                        View
                      </button>
                      <button type="button" className="btn-del" onClick={() => handleDeleteRfeDoc(doc.id)} title="Delete">✕</button>
                    </div>
                  ))}
                </div>
              </>
            )}
          </aside>

          {/* Right — Chat */}
          <div className="panel chat-panel">
            <div className="panel-title"><span>Chat</span></div>

            <div className="chat-messages">
              {chatHistory.length === 0 && !isAsking ? (
                <div className="chat-empty">
                  {selectedRfe ? 'Ask a question about this RFP below.' : 'Select an RFP to start chatting.'}
                </div>
              ) : chatHistory.map(item => {
                const proj = projects.find(p => p.project_id === item.project_id);
                return (
                  <div key={item.id} className="chat-pair">
                    <div className="bubble bubble-user">
                      <span className="bubble-label">You</span>
                      {proj && (
                        <div className="chat-project-badge">
                          <span className="chat-project-icon">📁</span>
                          {proj.project_name}
                        </div>
                      )}
                      <p>{item.question}</p>
                    </div>
                    <div className="bubble bubble-bot">
                      <span className="bubble-label">Copilot</span>
                      <p className="response-text">{item.answer}</p>
                    </div>
                  </div>
                );
              })}
              {isAsking && (
                <div className="bubble bubble-bot">
                  <span className="bubble-label">Copilot</span>
                  <p className="thinking">Thinking…</p>
                </div>
              )}
              <div ref={chatEndRef} />
            </div>

            <div className="chat-input-area">
              <div className="chat-context-row">
                <label htmlFor="chatProjectSelect" className="chat-context-label">
                  📁 Project context
                </label>
                <select
                  id="chatProjectSelect"
                  className="chat-context-select"
                  value={chatProject}
                  onChange={e => setChatProject(e.target.value)}
                >
                  <option value="">No project (RFP docs only)</option>
                  {projects.map(p => (
                    <option key={p.project_id} value={p.project_id}>{p.project_name}</option>
                  ))}
                </select>
              </div>
              <form className="chat-input-row" onSubmit={handleAskQuestion}>
                <textarea
                  className="chat-textarea"
                  placeholder="Ask a question about this RFP… (Enter to send, Shift+Enter for newline)"
                  value={question}
                  onChange={e => setQuestion(e.target.value)}
                  onKeyDown={e => { if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); handleAskQuestion(); } }}
                  rows={2}
                  disabled={isAsking}
                />
                <button type="submit" className="btn btn-primary btn-ask" disabled={isAsking || !question.trim()}>
                  {isAsking ? '…' : 'Ask'}
                </button>
              </form>
            </div>
          </div>
        </div>

      ) : (

        /* ══ PROJECT WORKSPACE ══ */
        <div className="workspace workspace-single">
          <div className="panel proj-panel">

            {/* Project selector section */}
            <div className="panel-selector">
              <div className="selector-row">
                <select
                  className="selector-select"
                  value={selectedProject}
                  onChange={e => { setSelectedProject(e.target.value); setShowCreateProject(false); }}
                >
                  <option value="">Select project…</option>
                  {projects.map(p => (
                    <option key={p.project_id} value={p.project_id}>{p.project_name}</option>
                  ))}
                </select>
                <button
                  type="button"
                  className={`btn btn-sm ${showCreateProject ? 'btn-muted' : 'btn-primary'}`}
                  onClick={() => setShowCreateProject(v => !v)}
                >
                  {showCreateProject ? '✕' : '+ New'}
                </button>
                {selectedProject && (
                  <button type="button" className="btn btn-sm btn-danger" onClick={handleDeleteProject} disabled={loading}>
                    Delete
                  </button>
                )}
              </div>

              {/* Inline project create form */}
              {showCreateProject && (
                <form className="inline-create" onSubmit={handleCreateProject}>
                  <div className="inline-field">
                    <label>Project Name</label>
                    <input value={newProjectName} onChange={e => setNewProjectName(e.target.value)} placeholder="e.g. Acme Corp Knowledge Base" />
                  </div>
                  <div className="inline-actions">
                    <button type="submit" className="btn btn-primary btn-sm" disabled={loading}>Create Project</button>
                    <button type="button" className="btn btn-muted btn-sm" onClick={() => setShowCreateProject(false)}>Cancel</button>
                  </div>
                </form>
              )}

              {/* Selected project info */}
              {selectedProjectData && !showCreateProject && (
                <div className="selector-info">
                  <span className="selector-info-name">{selectedProjectData.project_name}</span>
                  <span className="selector-info-meta">{projectDocuments.length} document{projectDocuments.length !== 1 ? 's' : ''}</span>
                </div>
              )}
            </div>

            {/* Docs area */}
            {!selectedProject ? (
              <div className="panel-empty">
                <p>Select a project above or create a new one to manage its documents.</p>
              </div>
            ) : (
              <>
                <div className="upload-box">
                  <div className="category-row">
                    <label htmlFor="uploadCat">Category</label>
                    <select id="uploadCat" value={uploadCategory} onChange={e => setUploadCategory(e.target.value)} className="cat-select">
                      {DOC_CATEGORIES.map(c => <option key={c} value={c}>{c}</option>)}
                    </select>
                  </div>
                  <input ref={projFileRef} type="file" accept=".pdf,.docx" className="file-input"
                    onChange={e => setProjUploadFile(e.target.files?.[0] ?? null)} />
                  <div className="upload-btns">
                    <button type="button" className="btn btn-primary btn-sm" onClick={handleUploadProjectDoc} disabled={loading || !projUploadFile}>
                      Upload Document
                    </button>
                  </div>
                </div>

                <div className="proj-doc-grid">
                  {projectDocuments.length === 0 ? (
                    <p className="hint" style={{ padding: '12px 0' }}>No documents yet. Upload files above.</p>
                  ) : DOC_CATEGORIES.filter(c => docsByCategory[c].length > 0).map(cat => (
                    <div key={cat} className="cat-group">
                      <div className="cat-label">
                        {cat}
                        <span className="cat-count">{docsByCategory[cat].length}</span>
                      </div>
                      {docsByCategory[cat].map(doc => (
                        <div key={doc.id} className="doc-item">
                          <span className="doc-type-badge">{isPdf(doc.filename) ? 'PDF' : 'DOC'}</span>
                          <span className="doc-name" title={doc.filename}>{doc.filename}</span>
                          <span className="doc-date">{new Date(doc.uploaded_at).toLocaleDateString()}</span>
                          <button type="button" className="btn-view"
                            onClick={() => setModal({ url: projectFileUrl(doc), filename: doc.filename })}>
                            View
                          </button>
                          <button type="button" className="btn-del" onClick={() => handleDeleteProjectDoc(doc.id)} title="Delete">✕</button>
                        </div>
                      ))}
                    </div>
                  ))}
                </div>
              </>
            )}
          </div>
        </div>
      )}

      {/* ── Document viewer modal ── */}
      {modal && (
        <div className="overlay" onClick={() => setModal(null)}>
          <div className="modal-box" onClick={e => e.stopPropagation()}>
            <div className="modal-header">
              <span className="modal-filename" title={modal.filename}>{modal.filename}</span>
              <button type="button" className="modal-close" onClick={() => setModal(null)}>✕</button>
            </div>
            <div className="modal-body">
              {isPdf(modal.filename) ? (
                <iframe src={modal.url} className="modal-iframe" title={modal.filename} />
              ) : (
                <div className="modal-docx">
                  <div className="modal-docx-icon">📄</div>
                  <p className="modal-docx-name">{modal.filename}</p>
                  <p className="hint">DOCX files can&apos;t be previewed in the browser.</p>
                  <a href={modal.url} download={modal.filename} className="btn btn-primary">
                    ↓ Download to view
                  </a>
                </div>
              )}
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
