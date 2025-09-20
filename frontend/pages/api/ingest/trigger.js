export default async function handler(req, res) {
  // In dev, proxying to backend /api/ingest/trigger/
  try {
    const backendResp = await fetch(process.env.BACKEND_API || 'http://localhost:8000/api/ingest/trigger/', {method:'POST'});
    const data = await backendResp.json();
    return res.status(200).json(data);
  } catch (e) {
    return res.status(500).json({error: e.message});
  }
}
