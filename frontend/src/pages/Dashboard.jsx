import React, { useEffect, useState } from 'react'
import { serverDate } from '../lib/api'
export default function Dashboard(){
  const [time,setTime] = useState('')
  const [unlocked,setUnlocked] = useState(false)
  useEffect(()=>{ serverDate().then(v=>setTime(v.server_time)).catch(()=>{}) },[])
  return (
    <div className='card'>
      <div className='flex items-center justify-between'>
        <div>
          <div className='text-slate-500 text-sm'>Heure serveur</div>
          <div className='font-mono'>{time || '...'}</div>
        </div>
        <button className='btn btn-outline' onClick={()=>setUnlocked(v=>!v)}>{unlocked?'Verrouiller':'Déverrouiller'}</button>
      </div>
      <div className='grid grid-cols-2 sm:grid-cols-4 gap-3 mt-4'>
        <a className={`btn ${unlocked?'btn-primary':'btn-outline'} `} href='/notes/new' aria-disabled={!unlocked}>Écrire</a>
        <a className={`btn ${unlocked?'btn-primary':'btn-outline'} `} href='/notes' aria-disabled={!unlocked}>Modifier</a>
        <a className={`btn ${unlocked?'btn-primary':'btn-outline'} `} href='/notes' aria-disabled={!unlocked}>Lire(x)</a>
        <a className={`btn ${unlocked?'btn-primary':'btn-outline'} `} href='/notes' aria-disabled={!unlocked}>Upload</a>
      </div>
    </div>
  )
}
