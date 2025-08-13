const API_URL = import.meta.env.VITE_API_URL

function authHeaders(){
  const t = localStorage.getItem('token')
  return t ? { Authorization: `Bearer ${t}` } : {}
}

export async function login(username, password){
  const r = await fetch(`${API_URL}/api/auth/login/`,{
    method:'POST', headers:{'Content-Type':'application/json'},
    body: JSON.stringify({username,password})
  })
  if(!r.ok) throw new Error('auth_failed')
  const j = await r.json()
  localStorage.setItem('token', j.access)
  return j
}

export async function serverDate(){
  const r = await fetch(`${API_URL}/api/server-date/`)
  return r.json()
}

export async function listNotes(){
  const r = await fetch(`${API_URL}/api/notes/`,{ headers: { ...authHeaders() }})
  if(!r.ok) throw new Error('notes_failed'); return r.json()
}

export async function createNote(payload){
  const r = await fetch(`${API_URL}/api/notes/`,{
    method:'POST', headers:{'Content-Type':'application/json', ...authHeaders()},
    body: JSON.stringify(payload)
  })
  if(!r.ok) throw new Error('create_failed'); return r.json()
}

export async function uploadAnnexes(noteId, files=[], links=[]){
  const fd = new FormData()
  files.forEach(f=>fd.append('files', f))
  links.forEach((l,i)=>fd.append(`link_${i}`, l))
  const r = await fetch(`${API_URL}/api/notes/${noteId}/annexes/`,{
    method:'POST', headers:{ ...authHeaders() }, body: fd
  })
  if(!r.ok) throw new Error('upload_failed'); return r.json()
}

export async function setStatus(noteId, status){
  const r = await fetch(`${API_URL}/api/notes/${noteId}/set_status/`,{
    method:'POST', headers:{'Content-Type':'application/json', ...authHeaders()},
    body: JSON.stringify({status})
  })
  if(!r.ok) throw new Error('status_failed'); return r.json()
}

export async function validateWithSchema(noteId, schema_id){
  const r = await fetch(`${API_URL}/api/notes/${noteId}/validate_with_schema/`,{
    method:'POST', headers:{'Content-Type':'application/json', ...authHeaders()},
    body: JSON.stringify({schema_id})
  })
  if(!r.ok) throw new Error('schema_failed'); return r.json()
}

export async function advance(noteId){
  const r = await fetch(`${API_URL}/api/notes/${noteId}/advance/`,{
    method:'POST', headers:{...authHeaders()}
  })
  return r.json()
}
