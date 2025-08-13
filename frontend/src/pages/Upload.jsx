import React, { useState } from 'react'
import { useParams } from 'react-router-dom'
import { uploadAnnexes } from '../lib/api'
export default function Upload(){
  const { id } = useParams()
  const [files,setFiles]=useState([])
  const [links,setLinks]=useState('')
  async function submit(e){
    e.preventDefault()
    await uploadAnnexes(id, Array.from(files), links.split(',').map(s=>s.trim()).filter(Boolean))
    alert('Annexes envoyées'); window.history.back()
  }
  return (
    <form className='card space-y-3' onSubmit={submit}>
      <h2 className='text-lg font-semibold'>Upload Annexes</h2>
      <input type='file' multiple onChange={e=>setFiles(e.target.files)} className='block' />
      <input className='input' placeholder='Liens séparés par des virgules' value={links} onChange={e=>setLinks(e.target.value)} />
      <button className='btn btn-primary'>Envoyer</button>
    </form>
  )
}
