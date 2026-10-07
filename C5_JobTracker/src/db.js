import { openDB } from 'idb'

const DATABASE_NAME = 'job-tracker-local'
const DATABASE_VERSION = 1
const STORE_NAME = 'jobs'

const databasePromise = openDB(DATABASE_NAME, DATABASE_VERSION, {
  upgrade(database) {
    if (!database.objectStoreNames.contains(STORE_NAME)) {
      const store = database.createObjectStore(STORE_NAME, { keyPath: 'id' })
      store.createIndex('status', 'status')
      store.createIndex('dateApplied', 'dateApplied')
      store.createIndex('company', 'company')
    }
  },
})

export async function getAllJobs() {
  return (await databasePromise).getAll(STORE_NAME)
}

export async function saveJob(job) {
  const database = await databasePromise
  await database.put(STORE_NAME, job)
  return job
}

export async function removeJob(id) {
  const database = await databasePromise
  await database.delete(STORE_NAME, id)
}

export async function replaceAllJobs(jobs) {
  const database = await databasePromise
  const transaction = database.transaction(STORE_NAME, 'readwrite')
  await transaction.store.clear()
  for (const job of jobs) {
    await transaction.store.put(job)
  }
  await transaction.done
}
