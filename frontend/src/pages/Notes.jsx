import React, { useEffect, useState } from 'react'
import { listNotes } from '../lib/api'
import { Link } from 'react-router-dom'
export default function Notes(){
  const [items,setItems]=useState([])
  useEffect(()=>{ listNotes().then(setItems).catch(()=>{}) },[])
  return (
    <div className='card'>
      <div className='flex items-center justify-between mb-3'>
        <h2 className='text-lg font-semibold'>Notes</h2>
        <a className='btn btn-primary' href='/notes/new'>Nouvelle note</a>
      </div>
      <div className='space-y-2'>
        {items.map(n=>(
          <div key={n.id} className='flex items-center justify-between border rounded-lg p-3'>
            <div>
              <div className='font-medium'>{n.number} <span className='badge ml-2'>{n.status}</span></div>
              <div className='text-xs text-slate-500'>v{n.version} — {new Date(n.created_at).toLocaleString()}</div>
            </div>
            <div className='flex gap-2'>
              <Link className='btn btn-outline' to={`/notes/${n.id}/upload`}>Upload</Link>
              <Link className='btn btn-outline' to={`/notes/${n.id}/process`}>Traitement</Link>
            </div>
          </div>
        ))}
        {items.length===0 && <div className='text-slate-500 text-sm'>Aucune note</div>}
      </div>
    </div>
  )
}
