# Job Tracker

A local-first job application board built with React, Vite, Tailwind CSS, and IndexedDB. Job records stay in this browser; no account, backend, or network API is used.

## Run locally

```sh
npm install
npm run dev
```

## Features

- Six-stage Kanban board with drag-and-drop status changes
- Add, edit, and delete job records
- Search by company or role and sort by applied date
- Resume-name suggestions based on existing records
- JSON backup export and restore
- Light and dark themes
- Persistent browser storage through IndexedDB (`idb`)

Use **Export backup** periodically to keep a copy of your records. Importing a backup replaces the current local records after confirmation. Clearing browser site data removes the local database.
