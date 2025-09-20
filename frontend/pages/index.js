import useSWR from 'swr'
const fetcher = (url) => fetch(url).then(r => r.json())

export default function Home() {
  const {data, error} = useSWR('/api/jobs', fetcher)
  return (
    <div style={{padding: 20, fontFamily: 'Arial'}}>
      <h1>Recruiting Voicemail Engine - Dashboard</h1>
      <p>This is a simple demo frontend. Configure the backend API proxy in production.</p>
      <button onClick={async ()=> {
        await fetch('/api/ingest/trigger/', {method:'POST'});
        alert('Ingest triggered (backend must be running)');
      }}>Trigger Ingest</button>
      <h2>Recent Jobs</h2>
      {error && <div>Error loading jobs</div>}
      {data ? (
        <ul>
          {data.map(j => (
            <li key={j.id}>{j.company_name} — {j.title} (posted: {j.posted_at})</li>
          ))}
        </ul>
      ) : <div>Loading...</div>}
    </div>
  )
}
