import { useEffect, useMemo, useRef, useState } from 'react'
import {
  closestCorners,
  DndContext,
  DragOverlay,
  KeyboardSensor,
  PointerSensor,
  useDroppable,
  useSensor,
  useSensors,
} from '@dnd-kit/core'
import { sortableKeyboardCoordinates, SortableContext, useSortable, verticalListSortingStrategy } from '@dnd-kit/sortable'
import { CSS } from '@dnd-kit/utilities'
import {
  ArchiveRestore,
  ArrowDownWideNarrow,
  ArrowUpDown,
  BriefcaseBusiness,
  Building2,
  CalendarDays,
  Check,
  ChevronDown,
  CircleHelp,
  Clock3,
  Download,
  ExternalLink,
  FileText,
  GripVertical,
  Link2,
  Moon,
  MoreHorizontal,
  Plus,
  Search,
  Sun,
  Trash2,
  X,
} from 'lucide-react'
import { getAllJobs, removeJob, replaceAllJobs, saveJob } from './db.js'

const STATUSES = [
  { id: 'wishlist', label: 'Wishlist', tone: 'wishlist' },
  { id: 'applied', label: 'Applied', tone: 'applied' },
  { id: 'follow-up', label: 'Follow-up', tone: 'follow-up' },
  { id: 'interview', label: 'Interview', tone: 'interview' },
  { id: 'offer', label: 'Offer', tone: 'offer' },
  { id: 'rejected', label: 'Rejected', tone: 'rejected' },
]
const STATUS_IDS = new Set(STATUSES.map((status) => status.id))
const THEME_KEY = 'job-tracker-theme'

function today() {
  return new Date().toISOString().slice(0, 10)
}

function newJob(status = 'wishlist') {
  return {
    id: crypto.randomUUID(),
    company: '',
    title: '',
    linkedinUrl: '',
    resume: '',
    dateApplied: today(),
    salary: '',
    notes: '',
    status,
    createdAt: new Date().toISOString(),
    updatedAt: new Date().toISOString(),
  }
}

function daysSince(dateString) {
  if (!dateString) return 0
  const start = new Date(`${dateString}T00:00:00`)
  if (Number.isNaN(start.getTime())) return 0
  return Math.max(0, Math.floor((new Date().setHours(0, 0, 0, 0) - start.getTime()) / 86400000))
}

function formatDate(dateString) {
  if (!dateString) return 'Date not set'
  return new Date(`${dateString}T00:00:00`).toLocaleDateString('en', {
    month: 'short',
    day: 'numeric',
    year: 'numeric',
  })
}

function validLinkedInUrl(value) {
  if (!value) return true
  try {
    const url = new URL(value)
    return url.protocol === 'https:' && (url.hostname === 'linkedin.com' || url.hostname.endsWith('.linkedin.com'))
  } catch {
    return false
  }
}

function SortableJobCard({ job, onEdit, onDelete, dragging = false }) {
  const {
    attributes,
    listeners,
    setNodeRef,
    transform,
    transition,
    isDragging,
  } = useSortable({ id: job.id })
  const style = {
    transform: CSS.Transform.toString(transform),
    transition,
    opacity: isDragging ? 0.35 : 1,
  }
  const elapsed = daysSince(job.dateApplied)
  const ageLabel = job.status === 'wishlist' ? 'saved' : 'applied'

  return (
    <article
      ref={setNodeRef}
      style={style}
      className={`job-card status-${job.status}${dragging ? ' drag-preview' : ''}`}
      {...attributes}
    >
      <div className="card-topline">
        <button
          className="drag-handle icon-button"
          type="button"
          aria-label={`Drag ${job.company} card`}
          title="Drag to change status"
          {...listeners}
        >
          <GripVertical size={16} />
        </button>
        <span className="card-age"><Clock3 size={12} /> {elapsed}d {ageLabel}</span>
        <div className="card-menu">
          <button className="icon-button card-menu-trigger" type="button" aria-label={`Edit ${job.company}`} title="Edit job" onClick={() => onEdit(job)}>
            <MoreHorizontal size={17} />
          </button>
          <div className="card-menu-options">
            <button type="button" onClick={() => onEdit(job)}><FileText size={14} /> Edit details</button>
            <button type="button" className="danger-action" onClick={() => onDelete(job)}><Trash2 size={14} /> Delete job</button>
          </div>
        </div>
      </div>
      <div className="company-row">
        <span className={`company-mark mark-${job.status}`} aria-hidden="true">{job.company.trim().slice(0, 1).toUpperCase()}</span>
        <div className="company-title">
          <h3 title={job.company}>{job.company}</h3>
          <p title={job.title}>{job.title}</p>
        </div>
      </div>
      {job.resume && <div className="resume-tag"><FileText size={12} /> <span>{job.resume}</span></div>}
      <div className="card-divider" />
      <div className="card-footer">
        <span className="card-date"><CalendarDays size={13} /> {formatDate(job.dateApplied)}</span>
        {job.linkedinUrl ? (
          <a className="linkedin-link" href={job.linkedinUrl} target="_blank" rel="noreferrer" aria-label={`Open ${job.company} job listing on LinkedIn`} title="Open LinkedIn job listing">
            <Link2 size={14} />
          </a>
        ) : <span className="link-placeholder" aria-label="No LinkedIn link"><Link2 size={14} /></span>}
      </div>
    </article>
  )
}

function BoardColumn({ status, jobs, sortOrder, onAdd, onEdit, onDelete }) {
  const { setNodeRef, isOver } = useDroppable({ id: status.id })
  const sortedJobs = [...jobs].sort((left, right) => {
    const dateOrder = (left.dateApplied || '').localeCompare(right.dateApplied || '')
    return sortOrder === 'oldest' ? dateOrder : -dateOrder
  })

  return (
    <section ref={setNodeRef} className={`board-column column-${status.tone}${isOver ? ' column-over' : ''}`} aria-label={`${status.label} jobs`}>
      <header className="column-heading">
        <div className="column-label">
          <span className={`status-dot dot-${status.tone}`} />
          <h2>{status.label}</h2>
          <span className="column-count">{jobs.length}</span>
        </div>
        <button className="icon-button column-add" type="button" aria-label={`Add job to ${status.label}`} title={`Add to ${status.label}`} onClick={() => onAdd(status.id)}>
          <Plus size={15} />
        </button>
      </header>
      <SortableContext items={sortedJobs.map((job) => job.id)} strategy={verticalListSortingStrategy}>
        <div className="column-cards">
          {sortedJobs.map((job) => (
            <SortableJobCard key={job.id} job={job} onEdit={onEdit} onDelete={onDelete} />
          ))}
          {jobs.length === 0 && (
            <div className="column-empty">
              <span className={`empty-mark empty-${status.tone}`} />
              <span>{status.id === 'wishlist' ? 'Save a role for later' : 'Nothing here yet'}</span>
            </div>
          )}
        </div>
      </SortableContext>
    </section>
  )
}

function JobModal({ initialJob, resumes, onClose, onSave }) {
  const [form, setForm] = useState(() => ({ ...initialJob }))
  const [error, setError] = useState('')
  const firstInput = useRef(null)
  const isEditing = Boolean(initialJob.company)

  useEffect(() => {
    firstInput.current?.focus()
  }, [])

  useEffect(() => {
    function closeOnEscape(event) {
      if (event.key === 'Escape') onClose()
    }
    window.addEventListener('keydown', closeOnEscape)
    return () => window.removeEventListener('keydown', closeOnEscape)
  }, [onClose])

  function update(field, value) {
    setForm((current) => ({ ...current, [field]: value }))
  }

  function submit(event) {
    event.preventDefault()
    if (!form.company.trim() || !form.title.trim()) {
      setError('Company and role are required.')
      return
    }
    if (!validLinkedInUrl(form.linkedinUrl.trim())) {
      setError('Enter a valid LinkedIn URL beginning with https://.')
      return
    }
    onSave({
      ...form,
      company: form.company.trim(),
      title: form.title.trim(),
      linkedinUrl: form.linkedinUrl.trim(),
      resume: form.resume.trim(),
      salary: form.salary.trim(),
      notes: form.notes.trim(),
      dateApplied: form.dateApplied || today(),
      updatedAt: new Date().toISOString(),
    })
  }

  return (
    <div className="modal-backdrop" onMouseDown={(event) => event.target === event.currentTarget && onClose()}>
      <section className="job-modal" role="dialog" aria-modal="true" aria-labelledby="job-modal-title">
        <header className="modal-header">
          <div>
            <span className="eyebrow">APPLICATION DETAILS</span>
            <h2 id="job-modal-title">{isEditing ? 'Edit opportunity' : 'Add an opportunity'}</h2>
          </div>
          <button className="icon-button modal-close" type="button" onClick={onClose} aria-label="Close form"><X size={19} /></button>
        </header>
        <form onSubmit={submit}>
          <div className="form-grid">
            <label className="field field-full">
              <span>Company <b>*</b></span>
              <div className="input-with-icon"><Building2 size={16} /><input ref={firstInput} value={form.company} onChange={(event) => update('company', event.target.value)} placeholder="e.g. Linear" required maxLength={100} /></div>
            </label>
            <label className="field field-full">
              <span>Role <b>*</b></span>
              <input value={form.title} onChange={(event) => update('title', event.target.value)} placeholder="e.g. Senior Product Designer" required maxLength={140} />
            </label>
            <label className="field field-full">
              <span>LinkedIn job URL</span>
              <div className="input-with-icon"><Link2 size={16} /><input type="url" value={form.linkedinUrl} onChange={(event) => update('linkedinUrl', event.target.value)} placeholder="https://www.linkedin.com/jobs/view/..." /></div>
            </label>
            <label className="field">
              <span>Resume used</span>
              <input list="resume-options" value={form.resume} onChange={(event) => update('resume', event.target.value)} placeholder="Choose or type a name" maxLength={100} />
              <datalist id="resume-options">{resumes.map((resume) => <option value={resume} key={resume} />)}</datalist>
            </label>
            <label className="field">
              <span>{form.status === 'wishlist' ? 'Date saved' : 'Date applied'}</span>
              <input type="date" value={form.dateApplied || ''} onChange={(event) => update('dateApplied', event.target.value)} />
            </label>
            <label className="field field-full">
              <span>Salary range</span>
              <input value={form.salary} onChange={(event) => update('salary', event.target.value)} placeholder="e.g. $150-180K or ₹25-30 LPA" maxLength={80} />
            </label>
            <label className="field field-full">
              <span>Notes</span>
              <textarea value={form.notes} onChange={(event) => update('notes', event.target.value)} placeholder="Recruiter, referral, next steps..." rows={3} maxLength={1200} />
            </label>
            <label className="field field-full">
              <span>Stage</span>
              <select value={form.status} onChange={(event) => update('status', event.target.value)}>
                {STATUSES.map((status) => <option key={status.id} value={status.id}>{status.label}</option>)}
              </select>
            </label>
          </div>
          {error && <p className="form-error" role="alert">{error}</p>}
          <footer className="modal-actions">
            <button className="button button-quiet" type="button" onClick={onClose}>Cancel</button>
            <button className="button button-primary" type="submit"><Check size={16} /> {isEditing ? 'Save changes' : 'Add to tracker'}</button>
          </footer>
        </form>
      </section>
    </div>
  )
}

function App() {
  const [jobs, setJobs] = useState([])
  const [ready, setReady] = useState(false)
  const [query, setQuery] = useState('')
  const [sortOrder, setSortOrder] = useState('newest')
  const [modalJob, setModalJob] = useState(null)
  const [theme, setTheme] = useState(() => localStorage.getItem(THEME_KEY) || 'light')
  const [activeId, setActiveId] = useState(null)
  const [notice, setNotice] = useState('')
  const [storageError, setStorageError] = useState('')
  const importRef = useRef(null)
  const searchRef = useRef(null)
  const sensors = useSensors(
    useSensor(PointerSensor, { activationConstraint: { distance: 7 } }),
    useSensor(KeyboardSensor, { coordinateGetter: sortableKeyboardCoordinates }),
  )

  useEffect(() => {
    let cancelled = false
    getAllJobs()
      .then((storedJobs) => {
        if (!cancelled) setJobs(storedJobs)
      })
      .catch(() => {
        if (!cancelled) setStorageError('Local storage could not be opened. Check that browser storage is available.')
      })
      .finally(() => {
        if (!cancelled) setReady(true)
      })
    return () => { cancelled = true }
  }, [])

  useEffect(() => {
    document.documentElement.dataset.theme = theme
    localStorage.setItem(THEME_KEY, theme)
  }, [theme])

  useEffect(() => {
    if (!notice) return undefined
    const timeout = window.setTimeout(() => setNotice(''), 2800)
    return () => window.clearTimeout(timeout)
  }, [notice])

  useEffect(() => {
    function focusSearch(event) {
      const target = event.target
      const typing = target instanceof HTMLElement && (
        target.isContentEditable || ['INPUT', 'TEXTAREA', 'SELECT'].includes(target.tagName)
      )
      if (event.key !== '/' || typing || event.metaKey || event.ctrlKey || event.altKey) return
      event.preventDefault()
      searchRef.current?.focus()
    }
    window.addEventListener('keydown', focusSearch)
    return () => window.removeEventListener('keydown', focusSearch)
  }, [])

  const resumes = useMemo(() => [...new Set(jobs.map((job) => job.resume).filter(Boolean))].sort(), [jobs])
  const filteredJobs = useMemo(() => {
    const normalized = query.trim().toLocaleLowerCase()
    if (!normalized) return jobs
    return jobs.filter((job) => `${job.company} ${job.title}`.toLocaleLowerCase().includes(normalized))
  }, [jobs, query])
  const activeJob = jobs.find((job) => job.id === activeId)
  const totalApplied = jobs.filter((job) => job.status !== 'wishlist' && job.status !== 'rejected').length
  const interviewCount = jobs.filter((job) => job.status === 'interview').length
  const offerCount = jobs.filter((job) => job.status === 'offer').length

  async function persist(nextJob, message) {
    try {
      await saveJob(nextJob)
      setJobs((current) => {
        const index = current.findIndex((job) => job.id === nextJob.id)
        if (index < 0) return [nextJob, ...current]
        const updated = [...current]
        updated[index] = nextJob
        return updated
      })
      setStorageError('')
      if (message) setNotice(message)
    } catch {
      setStorageError('Could not save this change to this browser. Check available storage and try again.')
    }
  }

  async function handleDelete(job) {
    const approved = window.confirm(`Delete the ${job.title} role at ${job.company}? This cannot be undone.`)
    if (!approved) return
    try {
      await removeJob(job.id)
      setJobs((current) => current.filter((item) => item.id !== job.id))
      setNotice('Opportunity deleted')
      setStorageError('')
    } catch {
      setStorageError('Could not delete this opportunity from this browser.')
    }
  }

  async function handleDragEnd(event) {
    setActiveId(null)
    const { active, over } = event
    if (!over) return
    const movedJob = jobs.find((job) => job.id === active.id)
    if (!movedJob) return
    let nextStatus = STATUS_IDS.has(String(over.id)) ? String(over.id) : jobs.find((job) => job.id === over.id)?.status
    if (!nextStatus || nextStatus === movedJob.status) return
    await persist({ ...movedJob, status: nextStatus, updatedAt: new Date().toISOString() }, `Moved to ${STATUSES.find((status) => status.id === nextStatus).label}`)
  }

  function openNewJob(status = 'wishlist') {
    setModalJob(newJob(status))
  }

  async function handleSave(job) {
    const isNew = !jobs.some((item) => item.id === job.id)
    await persist(job, isNew ? 'Opportunity added' : 'Changes saved')
    setModalJob(null)
  }

  function exportBackup() {
    const backup = {
      format: 'job-tracker-backup',
      version: 1,
      exportedAt: new Date().toISOString(),
      jobs,
    }
    const blob = new Blob([JSON.stringify(backup, null, 2)], { type: 'application/json' })
    const url = URL.createObjectURL(blob)
    const anchor = document.createElement('a')
    anchor.href = url
    anchor.download = `job-tracker-backup-${today()}.json`
    anchor.click()
    URL.revokeObjectURL(url)
    setNotice('Backup downloaded')
  }

  async function importBackup(event) {
    const file = event.target.files?.[0]
    event.target.value = ''
    if (!file) return
    try {
      const parsed = JSON.parse(await file.text())
      const incoming = Array.isArray(parsed) ? parsed : parsed?.jobs
      if (!Array.isArray(incoming) || incoming.some((job) => !job || typeof job.id !== 'string' || !job.company?.trim() || !job.title?.trim() || !STATUS_IDS.has(job.status))) {
        throw new Error('Invalid backup structure')
      }
      const approved = window.confirm(`Restore ${incoming.length} job${incoming.length === 1 ? '' : 's'}? This replaces all jobs currently stored in this browser.`)
      if (!approved) return
      const cleaned = incoming.map((job) => ({
        id: job.id,
        company: String(job.company).trim(),
        title: String(job.title).trim(),
        linkedinUrl: typeof job.linkedinUrl === 'string' ? job.linkedinUrl : '',
        resume: typeof job.resume === 'string' ? job.resume : '',
        dateApplied: typeof job.dateApplied === 'string' ? job.dateApplied : today(),
        salary: typeof job.salary === 'string' ? job.salary : '',
        notes: typeof job.notes === 'string' ? job.notes : '',
        status: job.status,
        createdAt: typeof job.createdAt === 'string' ? job.createdAt : new Date().toISOString(),
        updatedAt: typeof job.updatedAt === 'string' ? job.updatedAt : new Date().toISOString(),
      }))
      await replaceAllJobs(cleaned)
      setJobs(cleaned)
      setNotice(`Restored ${cleaned.length} job${cleaned.length === 1 ? '' : 's'}`)
      setStorageError('')
    } catch (error) {
      if (error instanceof SyntaxError || error.message === 'Invalid backup structure') {
        setStorageError('This file is not a valid Job Tracker backup.')
      } else {
        setStorageError('Could not restore the backup. Your current data was kept if the import failed.')
      }
    }
  }

  return (
    <div className="app-shell" data-ready={ready}>
      <aside className="sidebar">
        <a className="brand" href="#top" aria-label="Job Tracker home">
          <span className="brand-icon"><BriefcaseBusiness size={19} strokeWidth={2.2} /></span>
          <span className="brand-name">work<span>folio</span></span>
        </a>
        <div className="workspace-label">PERSONAL WORKSPACE</div>
        <div className="side-current"><span className="workspace-glyph">S</span><span>Job search</span><ChevronDown size={14} /></div>
        <div className="side-section-label">TRACKER</div>
        <button className="side-link side-link-active" type="button"><span className="side-link-icon"><BriefcaseBusiness size={16} /></span> Opportunities <span className="side-count">{jobs.length}</span></button>
        <div className="sidebar-lower">
          <div className="local-status"><span className="local-pulse" /><span>Private & local</span><CircleHelp size={14} title="Your jobs are stored only in this browser." /></div>
          <p className="local-note">Your applications stay on this device. No account or server connected.</p>
          <div className="sidebar-rule" />
          <div className="sidebar-user"><div className="avatar">S</div><div><strong>Job seeker</strong><span>Personal board</span></div><MoreHorizontal size={16} /></div>
        </div>
      </aside>

      <main id="top" className="main-content">
        <header className="topbar">
          <div className="breadcrumbs"><span>Workspace</span><span className="crumb-slash">/</span><strong>Opportunities</strong></div>
          <div className="topbar-actions">
            <span className="local-pill"><span /> LOCAL DATA</span>
            <button className="icon-button theme-toggle" type="button" onClick={() => setTheme((current) => current === 'light' ? 'dark' : 'light')} aria-label={`Switch to ${theme === 'light' ? 'dark' : 'light'} mode`} title="Toggle color theme">
              {theme === 'light' ? <Moon size={17} /> : <Sun size={17} />}
            </button>
            <button className="button button-secondary backup-button" type="button" onClick={exportBackup}><Download size={15} /> <span>Export backup</span></button>
            <button className="icon-button import-button" type="button" onClick={() => importRef.current?.click()} aria-label="Import backup" title="Import a JSON backup"><ArchiveRestore size={17} /></button>
            <input ref={importRef} className="visually-hidden" type="file" accept="application/json,.json" onChange={importBackup} />
          </div>
        </header>

        <div className="page-wrap">
          <section className="page-intro">
            <div>
              <div className="eyebrow"><span className="eyebrow-rule" /> CAREER DESK <span className="eyebrow-index">01 / 06</span></div>
              <h1>Your next move,<br /><span>in one place.</span></h1>
              <p className="page-subtitle">A clearer view of every opportunity in motion.</p>
            </div>
            <div className="intro-actions">
              <button className="button button-quiet sort-button" type="button" onClick={() => setSortOrder((current) => current === 'newest' ? 'oldest' : 'newest')} title="Change date order">
                {sortOrder === 'newest' ? <ArrowDownWideNarrow size={16} /> : <ArrowUpDown size={16} />}
                <span>{sortOrder === 'newest' ? 'Newest first' : 'Oldest first'}</span>
              </button>
              <button className="button button-primary add-button" type="button" onClick={() => openNewJob()}><Plus size={17} /> Add opportunity</button>
            </div>
          </section>

          <section className="overview-strip" aria-label="Application overview">
            <div className="overview-item overview-total"><span className="overview-label">IN YOUR PIPELINE</span><span className="overview-value">{jobs.length.toString().padStart(2, '0')}</span><span className="overview-foot">total opportunities</span></div>
            <div className="overview-item"><span className="overview-label">ACTIVE APPLICATIONS</span><span className="overview-value">{totalApplied.toString().padStart(2, '0')}</span><span className="overview-foot">open pipeline roles</span></div>
            <div className="overview-item"><span className="overview-label">IN INTERVIEW</span><span className="overview-value">{interviewCount.toString().padStart(2, '0')}</span><span className="overview-foot">across all rounds</span></div>
            <div className="overview-item overview-offers"><span className="overview-label">OFFERS</span><span className="overview-value">{offerCount.toString().padStart(2, '0')}</span><span className="overview-foot">earned options</span></div>
            <div className="overview-aside"><div className="sparkline-wrap" aria-hidden="true"><span /><span /><span /><span /><span /><span /><span /><span /><span /><span /></div><span>ONE STEP AT A TIME</span></div>
          </section>

          <section className="board-toolbar" aria-label="Board tools">
            <div className="board-heading"><h2>Application board</h2><span>{filteredJobs.length} {filteredJobs.length === 1 ? 'role' : 'roles'}</span></div>
            <label className="search-box"><Search size={16} /><input ref={searchRef} value={query} onChange={(event) => setQuery(event.target.value)} placeholder="Search company or role" aria-label="Search by company or role" />{query && <button className="clear-search icon-button" type="button" aria-label="Clear search" onClick={() => setQuery('')}><X size={14} /></button>}<kbd>/</kbd></label>
          </section>

          {storageError && <div className="storage-alert" role="alert"><span>{storageError}</span><button type="button" onClick={() => setStorageError('')} aria-label="Dismiss error"><X size={16} /></button></div>}

          {!ready ? (
            <div className="loading-board" aria-label="Loading local applications"><span className="loading-mark" /><span>Opening your local board...</span></div>
          ) : (
            <DndContext sensors={sensors} collisionDetection={closestCorners} onDragStart={({ active }) => setActiveId(active.id)} onDragCancel={() => setActiveId(null)} onDragEnd={handleDragEnd}>
              <div className="board-scroll" role="region" aria-label="Job application Kanban board">
                <div className="board-grid">
                  {STATUSES.map((status) => (
                    <BoardColumn
                      key={status.id}
                      status={status}
                      jobs={filteredJobs.filter((job) => job.status === status.id)}
                      sortOrder={sortOrder}
                      onAdd={openNewJob}
                      onEdit={setModalJob}
                      onDelete={handleDelete}
                    />
                  ))}
                </div>
              </div>
              <DragOverlay dropAnimation={null}>
                {activeJob ? (
                  <article className={`job-card status-${activeJob.status} drag-preview`}>
                    <div className="card-topline"><span className="card-age"><GripVertical size={13} /> Moving opportunity</span></div>
                    <div className="company-row">
                      <span className={`company-mark mark-${activeJob.status}`}>{activeJob.company.trim().slice(0, 1).toUpperCase()}</span>
                      <div className="company-title"><h3>{activeJob.company}</h3><p>{activeJob.title}</p></div>
                    </div>
                  </article>
                ) : null}
              </DragOverlay>
            </DndContext>
          )}

          <footer className="board-footer"><span><span className="footer-live-dot" /> AUTOSAVES TO THIS BROWSER</span><span>DRAG A CARD TO UPDATE ITS STAGE</span></footer>
        </div>
      </main>

      {modalJob && <JobModal initialJob={modalJob} resumes={resumes} onClose={() => setModalJob(null)} onSave={handleSave} />}
      <div className={`toast ${notice ? 'toast-visible' : ''}`} role="status" aria-live="polite"><Check size={15} /> {notice}</div>
    </div>
  )
}

export default App
