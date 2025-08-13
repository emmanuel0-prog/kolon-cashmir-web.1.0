import React, { useState } from 'react'
import { createNote } from '../lib/api'
export default function Editor(){
  const [concern,setConcern]=useState('')
  const [faits,setFaits]=useState('')
  const [observations,setObs]=useState('')
  const [evaluation,setEval]=useState('')
  const [suggestions,setSug]=useState('')
  const [number,setNumber]=useState('NT-'+Math.random().toString(36).slice(2,7).toUpperCase())

  async function submit(e){
    e.preventDefault()
    const payload = { number, concern, faits, observations, evaluation, suggestions }
    const j = await createNote(payload)
    window.location.href = '/notes'
  }
  return (
    <form className='card space-y-3' onSubmit={submit}>
      <h2 className='text-lg font-semibold'>Rédaction</h2>
      <input className='input' value={number} onChange={e=>setNumber(e.target.value)} />
      <textarea className='textarea' rows='2' placeholder='CONCERNE (2 lignes max)' value={concern} onChange={e=>setConcern(e.target.value)} />
      <textarea className='textarea' rows='8' placeholder='FAITS (1 page)' value={faits} onChange={e=>setFaits(e.target.value)} />
      <textarea className='textarea' rows='6' placeholder='OBSERVATIONS (1 page)' value={observations} onChange={e=>setObs(e.target.value)} />
      <textarea className='textarea' rows='4' placeholder='EVALUATION (1/2 page)' value={evaluation} onChange={e=>setEval(e.target.value)} />
      <textarea className='textarea' rows='4' placeholder='SUGGESTIONS (1/2 page)' value={suggestions} onChange={e=>setSug(e.target.value)} />
      <div className='flex gap-2'>
        <button className='btn btn-primary'>Terminer & Envoyer</button>
        <a className='btn btn-outline' href='/notes'>Annuler</a>
      </div>
    </form>
  )
}
