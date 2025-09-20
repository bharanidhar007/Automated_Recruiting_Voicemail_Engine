export default async function handler(req, res) {
  // For dev: proxy to backend or return mock data
  return res.json([
    {id:1, company_name:'Acme Corp', title:'Senior Backend Engineer', posted_at:'2025-09-10'},
    {id:2, company_name:'Beta LLC', title:'Frontend Engineer', posted_at:'2025-09-15'}
  ])
}
